using UnityEngine;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using C=UnityEngine.Color;
public static partial class Splice {

    static void Dodge(float t,int l){
        float k=outq(t),g=grow(t+.01f,.15f,.9f);
        if(l==0){
            // Three contact prints register in sequence along the sidestep.
            for(int i=0;i<3;i++){
                float u=s(.09f*i,.74f+.12f*i,t), e=grow(u,.17f);
                V p=new V(-.49f+.37f*i+.2f*outq(u),.022f+.008f*i,0);
                V xx=(X+Z*.37f)*.29f,yy=(Z*.56f-X*.19f+Y*.011f);
                C ink=i==0?alpha(Port,.88f):i==1?alpha(Teal,.84f):Sky;
                card(p,xx*e,yy*e,ink,2);
                // Heel, ankle and toe split across the offset frames.
                V ankle=p-Z*.12f+Y*.22f*e;
                card(ankle,(X+Y*.19f)*.117f*e,(Y-X*.28f)*.24f*e,alpha(ink,.54f),5);
                card(p+Y*.083f*e+Z*.06f,X*.132f*e,(Z*.235f-Y*.046f)*e,alpha(ink,.76f),0);
                card(p+Y*.079f*e+Z*.28f,X*.113f*e,Y*.042f*e,ink);
                lash(p+Y*.036f+Z*.18f,xx*.84f*e,yy*.13f*e,ink,Ivory);
                lash(ankle+Y*.193f*e,(X+.17f*Y)*e*.237f,Y*.026f*e,ink,White);
            }
            for(int i=0;i<4;i++){
                float a=i*.086f;
                V point(float u,float v)=>new V((u-.5f)*1.89f*g+(k-.6f)*.8f,.061f+a+u*u*.17f+v*bell(u)*g,Sin(u*PI)*.3f-.17f-a);
                band(12,u=>point(u,.038f),u=>point(u,-.033f),i%2==0?Cyan:Sky,alpha(Teal,.4f),i==1?0:-1);
            }
        }
        if(l==1) for(int i=0;i<15;i++){
            float v=hash(i,2),w=hash(i,4),h=grow(t,.18f+v*.35f);
            V p=new V(-.12f+(v-.5f)*1.5f-.58f*k,.045f+.27f*w*h,(hash(i,5)-.5f)*.54f);
            lash(p,X*.23f*h,(Y+Z)*.016f*h,Teal,White);
        }
        if(l==2)gleam(new V(k-.53f,.13f,0),g*.15f,alpha(Cyan,.45f),4,.06f);
    }
    static void Guard(float t,int l){
        float r=outq(t/.24f),g=grow(t+.05f,.19f,.96f);
        V p=Z*(-.14f*grow(t,.37f));V x=xy(.19f),y=xy(1.76f);
        if(l==0){
            for(int i=0;i<6;i++){
                float a=Tau*i/6;
                V d=xy(a+.19f),side=xy(a+1.76f);
                V mid=p+d*(.27f*r+.06f);
                V m=.173f*g*side;
                V b=(d*.065f+Z*.059f)*g;
                card(mid,m,b,Port);
                card(mid+d*.022f,m,b*.52f,Ivory,0);
                lash(mid-d*.097f*g,m*.73f,d*.031f*g,Sky,White);
            }
            ring(p,x,y,0,.234f*r,.024f*g,White,Port,6);
            ring(p+Z*.012f,x,y,0,.216f*r,.21f*g,alpha(Sky,.54f),alpha(Port,.08f),6);
        }
        if(l==1)for(int i=0;i<10;i++){
            float a=i*2.38f;
            V f=xy(a);
            V q=p+f*(.25f+.355f*hash(i,3)*outq(t))-Z*(t*.31f);
            lash(q,(f-Z)*.076f*g,xy(a+1.57f)*.027f*g,Port,Ivory);
        }
        if(l==2)gleam(p,.24f*g,alpha(Sky,.42f));
    }
    static void Impact(float t,int l,int type){
        bool heavy=type==1,shatter=type==2;
        float r=heavy?1.2f:shatter?1.39f:.8f;
        float q=outq(t/.77f),g=grow(t+.051f,.155f,.68f)*r;
        if(l==0){
            if(shatter){
                for(int j=0;j<8;j++){
                    float a=j*PI/4+.32f;
                    V x=xy(a),y=xy(a+1.57f);
                    float z=grow(t+.04f,.24f,.96f);
                    V p=x*(.16f+.58f*q)+Z*((hash(j,1)-.5f)*q)-Y*(t*t*.56f);
                    card(p,(x+Z*(t-.2f))*.23f*z,(y-x*t)*.157f*z,j%2==0?Gold:White,7);
                    V r1=x*.38f*z;
                    lash(p-r1*.49f,r1*.65f,y*.067f*z,Wine,Amber);
                    lash(p+r1*.46f,r1*.23f,y*.023f*z,Gold,Ivory);
                }
                // Dislocated zig-zag fault, opening laterally.
                for(int j=-1;j<=1;j+=2){
                    V point(float u,float v)=>new V((j*.31f*q+.115f*Sin(13.3f*u)+.26f*(u-.5f)+v*bell(u))*g,(u-.5f)*1.35f*g,0);
                    band(5,u=>point(u,-.092f),u=>point(u,.067f),Wine,Gold);
                    band(5,u=>point(u,-.03f),u=>point(u,.019f),Ivory,White);
                }
            } else {
                for(int i=0;i<(heavy?9:5);i++){
                    float a=Tau*i/(heavy?9:5)+.37f+hash(i,11)*.23f;
                    V d=xy(a),w=xy(a+1.57f);
                    float y=(i%2==0?.92f:.61f)*(.71f+hash(i,2)*.29f);
                    V p=d*(y*.37f*g);
                    lash(p,d*y*.41f*g,w*.13f*g,heavy?Ink:Wine,heavy?Wine:Orange,.35f);
                    lash(p,d*y*.37f*g,w*.087f*g,heavy?Red:Amber,Gold,.29f);
                    lash(p*.85f,d*y*.292f*g,w*.039f*g,Ivory,White,.22f);
                }
                if(heavy){
                    arc(O,xy(.41f),xy(1.98f),.46f,4.36f,.096f+.64f*q,g*.091f,Orange,Wine,20,5);
                    arc(O,xy(.41f),xy(1.98f),3.31f,2.52f,.18f+.65f*q,g*.043f,Ivory,Amber);
                    lash(O,xy(2.28f)*.91f*g,xy(.72f)*.114f*g,Amber,White);
                }
            }
        }
        if(l==1){
            starburst(t,shatter?18:heavy?16:9,r*1.06f,shatter?Ink:Red,Gold,O,4+type);
            if(heavy||shatter)sprockets(t,heavy?7:12,r*.89f,Ink,Amber,.1f,.51f);
        }
        if(l==2){gleam(O,g*.46f,alpha(heavy?Orange:Gold,.55f));sparkle(O,g*.31f,White,.48f,1.31f);}
    }
    static void Whip(float t,int l,bool heavy){
        float k=sat(t),p=k*(.54f+.46f*k),erase=ease(1,1.47f,t);
        float g=(1-erase),amp=(heavy?1.21f:.83f)*g;
        V path(float u,float v,int j=0) {
            float a=p*Lerp(erase,1,u);
            float curl=Sin(a*PI);
            float swing=Sin((a*1.35f-t*.66f+.32f)*Tau);
            float width=(.47f+.53f*bell(u))*(heavy?.184f:.104f)*v*g;
            V bend=heavy?new V(.83f*swing,.86f+.38f*Cos(5*a+t*3),0):new V(-.8f+.39f*swing,.51f*swing+.22f,0);
            V w=xy(.71f+1.36f*a+.68f*Sin(6*a-t*4));
            return Z*(a*5)+bend*(curl*amp)+w*(width+j*curl*.27f*amp);
        }
        if(l==0){
            band(36,u=>path(u,1.27f),u=>path(u,-1.27f),Ink,heavy?Wine:Port);
            band(36,u=>path(u,1.06f),u=>path(u,-1.06f),heavy?Orange:Ivory,heavy?Red:Amber,0,4);
            band(36,u=>path(u,.72f),u=>path(u,.55f),White,Gold);
            band(36,u=>path(u,-1.28f),u=>path(u,-1.42f),White,heavy?Orange:Cyan);
            if(heavy){
                band(36,u=>path(u,.45f,-1),u=>path(u,-.49f,-1),Gold,Orange,0,4);
                band(36,u=>path(u,.58f,1),u=>path(u,-.48f,1),Orange,Wine,5,3);
            }
            V tip=path(1,0);
            float a=(heavy?-1.14f:.55f)+t;
            V f=xy(a+1.57f);
            lash(tip-Z*.28f*g,Z*.28f*g,xy(a)*.136f*g,Amber,White);
            lash(tip-Z*.23f*g,Z*.23f*g,f*.095f*g,Gold,White);
        }
        if(l==1){
            for(int i=0;i<3;i++){
                float b=(i-1.3f)*(heavy?2.41f:1.63f);
                V point(float u,float v)=>path(u,b*bell(u)+v*bell(u))+Y*Sin(PI*u)*.089f*g*i;
                band(18,u=>point(u,.063f),u=>point(u,-.063f),i==0?Sky:Gold,alpha(Ivory,.44f));
            }
            for(int i=0;i<11;i++){
                float a=hash(i,17);V c=path(a,0)+xy(i*2.4f)*.32f*bell(a)*g;
                card(c,(Z+Y*.35f)*.062f*g,xy(2.4f*i)*.036f*g,i%3==0?Sky:Ivory,7);
            }
        }
        if(l==2){
            gleam(path(1,0),g*.286f,alpha(Gold,.48f));sparkle(path(1,0),.183f*g,White,t*4);
        }
    }
}
