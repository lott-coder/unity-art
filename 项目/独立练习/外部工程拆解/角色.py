"""对本次两份 GLB 的导出采样点做骨架求值，提取网格高度，不执行外部脚本。"""
from pathlib import Path
import json
import struct
import numpy as np
from scipy.spatial.transform import Rotation, Slerp


class Character:
    def __init__(self, path):
        b = Path(path).read_bytes()
        size = struct.unpack_from('<I', b, 12)[0]
        self.g = json.loads(b[20:20 + size])
        self.bin = memoryview(b)[28 + size:]
        self.nodes = self.g['nodes']
        self.names = [n['name'] for n in self.nodes]
        self.skin = self.g['skins'][0]
        self.joints = np.array(self.skin['joints'])
        self.inv = self.read(self.skin['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1)
        self.parts = self.g['meshes'][0]['primitives']
        self.tracks = {a['name']: a for a in self.g['animations']}

    def read(self, i):
        a = self.g['accessors'][i]
        view = self.g['bufferViews'][a['bufferView']]
        assert 'byteStride' not in view and 'sparse' not in a
        start = view.get('byteOffset', 0) + a.get('byteOffset', 0)
        width = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)[a['type']]
        dtype = {5126: '<f4', 5123: '<u2', 5121: 'u1', 5125: '<u4'}[a['componentType']]
        arr = np.frombuffer(self.bin, dtype, a['count'] * width, start).reshape(-1, width)
        return arr / np.iinfo(dtype).max if a.get('normalized') else arr

    def attr(self, name, slot=0):
        return self.read(self.parts[slot]['attributes'][name])

    def counts(self):
        return {self.g['materials'][p['material']]['name']: len(self.read(p['indices'])) // 3
                for p in self.parts}

    def solve(self, clip):
        action = self.tracks[clip]
        inputs = [self.read(s['input']).ravel().astype(float) for s in action['samplers']]
        times = max(inputs, key=len)
        count = len(times)
        trs = {}
        for c in action['channels']:
            key = c['target']['path']
            i = c['sampler']
            sample = action['samplers'][i]
            x = inputs[i]
            data = self.read(sample['output'])
            if not np.array_equal(times, x):
                assert x[0] <= times[0] and x[-1] >= times[-1]
                if sample['interpolation'] == 'STEP':
                    data = data[np.searchsorted(x, times, side='right') - 1]
                elif key == 'rotation':
                    data = Slerp(x, Rotation.from_quat(data))(times).as_quat()
                else:
                    data = np.array([np.interp(times, x, col) for col in data.T]).T
            trs[c['target']['node'], key] = data
        world = np.zeros((count, len(self.nodes), 4, 4))

        def visit(i, parent):
            node = self.nodes[i]
            assert 'matrix' not in node

            def values(key, default):
                return trs.get((i, key), np.tile(node.get(key, default), (count, 1)))

            m = np.tile(np.eye(4), (count, 1, 1))
            m[:, :3, :3] = (Rotation.from_quat(values('rotation', [0, 0, 0, 1])).as_matrix()
                            * values('scale', [1, 1, 1])[:, None, :])
            m[:, :3, 3] = values('translation', [0, 0, 0])
            world[:, i] = parent @ m
            for child in node.get('children', []):
                visit(child, world[:, i])

        for root in self.g['scenes'][self.g['scene']]['nodes']:
            visit(root, np.eye(4))
        return times, world

    def feet(self, clip, pelvis, tags):
        times, world = self.solve(clip)
        skin = world[:, self.joints] @ self.inv
        pos = self.attr('POSITION')
        joint, weight = self.attr('JOINTS_0'), self.attr('WEIGHTS_0')
        assert np.allclose(weight.sum(axis=1), 1, atol=2e-4)
        low = []
        for side in ('L', 'R'):
            ids = [self.names.index(tag + '.' + side) for tag in tags]
            region = (weight * np.isin(self.joints[joint], ids)).sum(axis=1) >= .95
            v = np.c_[pos[region], np.ones(region.sum())]
            w = weight[region]
            matrices = skin[:, joint[region], 1, :]
            heights = np.einsum('tvki,vi,vk->tv', matrices, v, w)
            low.append(heights.min(axis=1))
        return np.column_stack([times, world[:, self.names.index(pelvis), 1, 3], *low])
