using UnityEngine;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using C=UnityEngine.Color;
public static partial class Splice {

    static void Ticket(float t,int l){
        float k=sat(t), fall=1-ease(1,1.133f,t), f=k*(.44f+.56f*k);
        float reach=5*f, span=Min(reach,2.45f)*fall;
        float size=(1-.32f*ease(.65f,1,t))*fall;
        V tip=Z*reach;
        if(l==0){
            // Twin torn ribbons curve out, turn face-on and meet in one sharp tip.
            for(int j=-1;j<=1;j+=2){
                V rail(float u,float offset){
                    float a=1-u;
                    float angle=.6f+u*.66f+t*1.5f;
                    V side=xy(angle-.39f);
                    float amp=Sin(a*2.7f)*size;
                    return tip-Z*(span*a)+side*(j*(.39f*amp+.054f*a*size))+
                        xy(angle+.79f+1.35f*Sin(a*3.2f))*(offset*size*(.47f+.8f*bell(u))*s(1,.87f,u));
                }
                band(20,u=>rail(u,.154f),u=>rail(u,-.15f),Wine,alpha(Red,.45f),5);
                band(20,u=>rail(u,.125f),u=>rail(u,-.12f),Orange,Red,0);
                band(20,u=>rail(u,.136f),u=>rail(u,.105f),Ivory,Gold);
                band(20,u=>rail(u,-.123f),u=>rail(u,-.148f),Red,Wine);
            }
            for(int j=0;j<4;j++){
                float a=.66f+t*1.95f+j*PI*.5f;
                V edge=xy(a),h=xy(a+1.57f);
                V p=tip-edge*0f-Z*(.48f*size);
                lash(p-edge*(.094f*size),Z*(.48f*size)+edge*(.094f*size),h*(.16f*size),Red,Amber,.6f);
                lash(p-edge*(.095f*size),Z*(.48f*size)+edge*(.095f*size),h*(.077f*size),Gold,White,.6f);
            }
            float d=1.15f-t*.95f;
            for(int i=0;i<2;i++){
                V axis=xy(.75f+t*1.8f);
                V a=axis*(d*(i==1?1:-1)*.39f);
                V p=tip+(a-Z*.36f)*size;
                V h=xy(t*1.8f+2.32f);
                card(p,(axis*.16f+Z*.07f)*size,h*.115f*size,i==0?Orange:Red,0);
            }
        }
        if(l==1){
            for(int i=0;i<18;i++){
                float a=i*2.4f+t*1.5f, u=hash(i,30);
                float r=(.18f+.52f*u)*size;
                V p=tip-Z*(u*span)+xy(a)*r;
                lash(p,(Z-xy(a)*.17f)*(.3f*size*hash(i,1)),xy(a+1)*.012f*size,Orange,i%3==0?White:Red);
            }
        }
        if(l==2){
            gleam(tip-Z*.125f,.46f*size,alpha(Orange,.6f));
            sparkle(tip,size*.21f,White,.82f+t);
        }
    }
    static void Wave(float t,int l){
        float k=sat(t),z=5*k*(.7f+.3f*k);
        float f=1-ease(1,1.145f,t);
        float w=(.28f+2.05f*outq(k))*f;
        float h=(.54f+.46f*ease(0,.5f,t))*f;
        V peak(float u){
            float a=2*u-1;
            return new V(a*w,h*(.085f*Sin(8*a+t*4)+.048f*Sin(15*a-t*9)+.11f*Abs(a)),z-.58f*a*a*h);
        }
        if(l==0){
            V surf(float u,float level){
                float a=2*u-1;
                float e=bell(u);
                return peak(u)+h*e*(Y*level-Z*(.36f-.82f*level+.19f*Sin(7*a)));
            }
            band(36,u=>surf(u,.27f),u=>surf(u,-.33f),alpha(Teal,.88f),alpha(Port,.18f),4,2);
            band(36,u=>surf(u,.23f),u=>surf(u,.09f),Cyan,Teal,5,2);
            band(36,u=>surf(u,.28f),u=>surf(u,.22f),White,Jade);
            band(36,u=>peak(u)+Y*(.021f*bell(u)*h),u=>peak(u)-Y*(.035f*bell(u)*h),White,Cyan);
            band(36,u=>surf(u,-.15f),u=>surf(u,-.185f),Teal,Cyan);
            // Paired breakers roll towards the centre, darker underside.
            for(int j=-1;j<=1;j+=2){
                V curl(float u,float r){
                    float a=u*4.52f-1.79f+t*.64f;
                    float v=(1.04f-.88f*u+r*bell(u))*h;
                    return X*j*(w*.67f+.51f*v*Cos(a))+Y*(h*.37f+.4f*v*Sin(a))+Z*(z-.35f*h+u*.17f*h);
                }
                band(22,u=>curl(u,.26f),u=>curl(u,-.29f),Teal,alpha(Port,.55f),4);
                band(22,u=>curl(u,.34f),u=>curl(u,.19f),White,Cyan);
                band(22,u=>curl(u,-.19f),u=>curl(u,-.29f),Cyan,Teal);
            }
        }
        if(l==1){
            for(int i=0;i<30;i++){
                float u=hash(i,17),a=Repeat(t*1.23f+hash(i,26),1),size=.06f*h*bell(a);
                V p=peak(u)+Y*(h*(.16f+(.12f+hash(i,23)*.35f)*bell(a)))-Z*(a*.69f*h);
                V q=X*(u-.5f)+Y*(.7f-a)-Z*.32f;
                lash(p,q*size*1.7f,(Y*(u-.5f)-X*.5f)*size,i%4==0?Teal:Cyan,White);
            }
            for(int j=0;j<3;j++){
                V trailing(float u,float v)=>peak(u)+h*(Y*(-.18f-.043f*j)+Z*(-.73f-j*.24f+v*bell(u)+.09f*Sin(12*u+6*t)));
                band(20,u=>trailing(u,.09f),u=>trailing(u,0),Cyan,alpha(Teal,.2f));
            }
        }
        if(l==2)for(int j=0;j<5;j++){
            var p=peak(.14f+j*.18f);
            gleam(p,.19f*h,alpha(Cyan,.37f),2.4f);
            sparkle(p+Y*.21f*h,h*(.06f+.075f*Sin(3*j+t*5)),White,.2f);
        }
    }
    static void Back(float t,int l){
        float q=sat(t), k=(1-ease(1,1.29f,t));
        V p=Z*(5*outq(q*.73f)/outq(.73f));
        if(l==0){
            for(int j=-1;j<=1;j+=2){
                V edge(float u,float v)=>p-Z*(Min(p.z,2.27f)*k*(1-u))+xy(.4f+u*1.6f)*(j*.25f*k*(1-u))+xy(2+u*1.6f)*v*k*bell(u);
                band(14,u=>edge(u,.09f),u=>edge(u,-.09f),Gold,White,0);
                band(14,u=>edge(u,-.07f),u=>edge(u,-.11f),Amber,Orange);
            }
            for(int i=0;i<3;i++)lash(p-Z*.5f*k,Z*.5f*k,xy(.95f*i)*k*.081f,Gold,White,.77f);
        }
        if(l==1)for(int i=0;i<10;i++){
            float a=i*2.22f,q1=hash(i,24);
            V pos=p-Z*Min(p.z,1.93f)*q1*k+xy(a)*.36f*q1*k;
            card(pos,(Z*.07f+xy(a)*.048f)*k,xy(a+1.57f)*.048f*k,i%2==0?Gold:White,7);
        }
        if(l==2)gleam(p,.28f*k,alpha(Gold,.48f));
    }
    static void Parry(float t,int l){
        float k=grow(t+.044f,.16f,.62f),u=outq(t/.63f);
        float a=.79f+.22f*u;
        V x=xy(a),y=xy(a+PI*.5f);
        if(l==0){
            V p=x*((u-.45f)*.38f);
            lash(p,x*(1.17f*k),y*(.106f*k),Ink,Orange,.43f);
            lash(p,x*(1.14f*k),y*(.083f*k),Amber,Gold,.43f);
            lash(p,x*(1.09f*k),y*(.049f*k),White,White,.43f);
            lash(p-y*.065f*k+x*.16f*k,x*.86f*k,y*.012f*k,Gold,White);
            for(int i=-1;i<=1;i+=2){
                float r=.22f+.38f*u;
                arc(O,x,Y*.18f+Z,.63f+u*.32f+(i==1?0:PI),1.97f,r,.088f*k,Gold,Orange,16,0);
            }
            float g=grow(t+.042f,.24f,.81f);
            for(int i=0;i<4;i++){
                V e=xy(i*PI*.5f+.18f),v=xy(i*PI*.5f+1.75f);
                V h=(e+v)*(.142f+.195f*u);
                card(h-e*.075f*g,e*.094f*g,v*.014f*g,Gold);
                card(h-v*.075f*g,v*.094f*g,e*.014f*g,White);
            }
        }
        if(l==1){
            sprockets(t,15,.89f,Gold,White,.74f,.24f,5);
            starburst(t,14,1.04f,Amber,Gold,O,2,.36f,.57f);
        }
        if(l==2){
            gleam(O,.43f*k,alpha(Gold,.55f),1.48f,a);
            sparkle(O,.49f*k,White,a,1.25f);
            sparkle(x*.61f*k,.128f*k,White,.12f);
        }
    }
    static void Capture(float t,int l){
        float g=outq(t/.29f)*(1-ease(.65f,.99f,t));
        float r=1-ease(.14f,.63f,t);
        V p=Y*(.14f+Sin(PI*t)*.27f)-Z*.062f;
        float a=-.15f+.49f*r;
        V x=xy(a),y=xy(a+1.57f);
        if(l==0){
            card(p,x*.349f*g,y*.223f*g,Gold,2);
            card(p-Z*.005f,(x+Z*(r*.45f))*.285f*g,y*.175f*g,C.white,1);
            for(int j=-1;j<=1;j+=2)
                card(p+x*j*(.33f+.51f*r),x*.16f*r*g,y*.076f*r*g,Ivory,0);
        }
        if(l==1){
            for(int i=0;i<11;i++){
                V q=xy(2.4f*i);
                float k=ease(0,.63f,t);
                card(p+q*(.77f-.62f*k),q*.08f*grow(t,.15f,.6f),xy(2.4f*i+1.57f)*.043f*grow(t,.15f,.6f),i%3==1?White:Gold,7);
            }
        }
        if(l==2){
            float k=grow(t,.39f,.78f);
            sparkle(p+x*.266f*g+y*.16f*g,.154f*k,White,.15f);
            gleam(p,.35f*k,alpha(Gold,.22f),1.42f);
        }
    }
}
