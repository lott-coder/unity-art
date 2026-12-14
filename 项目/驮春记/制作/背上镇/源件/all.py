from town import *
roots();face();body();saddle();stalls();apricot();edges()
if Path('dawn.py').exists():exec(Path('dawn.py').read_text(encoding='utf8'))
save('final')
