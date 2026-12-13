using UnityEngine;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using C=UnityEngine.Color;
public static partial class Splice {

    // The same perforated print that closed on the reel reopens into an exposure.
    static void Cast(float t,int l,int kind){
        bool red=kind==0,back=kind==2;
        C edge=red?Orange:back?Jade:Cyan, mid=red?Red:Blue, baseInk=red?Wine:Port;
        float k=sat(t),g=1-ease(1,back?1.27f:1.21f,t),f=back?outq(k*.74f)/outq(.74f):k*(.64f+.36f*k);
        float z=f*5,span=Min(z,back?2.4f:2.97f)*g;
        V head=Z*z;
        float a=t*(back?-4.31f:3.31f);
        if(l==0){
            int count=red?3:2;
            for(int j=0;j<count;j++){
                float r=a+Tau*j/count;
                V trace(float u,float v){
                    float h=r+(back?4:-2.81f)*u;
                    float radius=(back?.79f:.5f)*(.4f+.6f*bell(u))*(1-.82f*u);
                    return head-Z*(span*(1-u))+
                        xy(h)*(g*radius)+xy(h+1.14f)*(v*g*bell(u));
                }
                band(20,u=>trace(u,.169f),u=>trace(u,-.169f),edge,alpha(baseInk,.35f),red?5:4,2);
                band(20,u=>trace(u,.15f),u=>trace(u,.091f),White,edge);
                band(20,u=>trace(u,-.029f),u=>trace(u,-.14f),edge,mid,0,2);
            }
            V x=xy(.3f*Sin(a*1.33f)),y=xy(.3f*Sin(a*1.33f)+PI*.5f);
            if(!back){
                float h=.34f*g;
                card(head-Z*.03f,x*h*1.17f,y*h*.77f,edge,2);
                card(head,(x+Z*.43f)*h,y*h*.61f,red?col(0xffbc88):col(0x8acfff),1);
            }
            else{
                for(int i=0;i<3;i++)
                    arc(head-Z*.092f*i,X,Y,a+2.094f*i,2.76f,.11f*g,.15f*g,White,Jade,14,4,.227f*g);
            }
            lash(head-Z*.38f*g,Z*.38f*g,xy(a)*.067f*g,edge,White);
        }
        if(l==1)for(int i=0;i<18;i++){
            float r=i*2.4f-a,v=hash(i,9);
            V p=head+xy(r)*(.55f*v*g)-Z*(span*v);
            if(i%2==0)card(p,(Z+xy(r))*.071f*g,xy(r+1.57f)*.052f*g,i%4==0?edge:White,7);
            else lash(p,Z*.23f*g,xy(r)*.021f*g,mid,White);
        }
        if(l==2){
            gleam(head,g*.55f,alpha(edge,.37f),1.32f,a);
            sparkle(head+xy(a)*.27f*g,.167f*g,White,.21f);
        }
    }
    static void Mark(float t,int l){
        float g=grow(t+.013f,.198f,.93f),r=outq(t/.34f),f=(1-ease(.47f,1,t));
        V x=xy(-.26f),y=xy(1.31f);
        if(l==0){
            V p=Z*.061f;
            card(p,x*.57f*r*f,y*.32f*r*f,Red,2);
            // Print burns in uneven tongues that lick upward and split open.
            for(int i=0;i<10;i++){
                float a=Tau*i/10+t*.93f,h=hash(i,13);
                V d=xy(a),w=xy(a+1.57f);
                V tongue(float u,float v){
                    float k=g*(.31f+h*.58f);
                    return d*(.21f*r*f+u*k*.68f)+w*((.085f*Sin(u*6-t*5)+v*bell(u))*g)+Y*(u*u*k*.69f)+Z*.04f*Sin(a);
                }
                band(8,u=>tongue(u,.18f),u=>tongue(u,-.052f),Wine,Red);
                band(8,u=>tongue(u,.129f),u=>tongue(u,-.014f),Red,Amber);
                band(8,u=>tongue(u*.71f,.083f),u=>tongue(u*.71f,.027f),Orange,White);
            }
            ring(O,x,y,.21f,r*.203f,.078f*g,Wine,Gold,26);
            ring(O,x,y,.18f,r*.155f,.158f*g,Red,Orange,26);
            for(int i=-1;i<=1;i+=2)lash(y*(i*.044f*g),x*.677f*g,y*.042f*g,Red,White);
        }
        if(l==1){
            starburst(t,13,1.21f,Red,Gold,O,5);
            for(int i=0;i<16;i++){
                float a=hash(i,15),k=s(a*.24f,.74f+.26f*a,t),w=grow(k,.35f);
                V p=xy(i*2.4f)*(.62f*outq(k))+Y*(k*k*.93f);
                lash(p,(X*.028f+Y*.082f)*w,X*.033f*w,Red,Gold);
            }
        }
        if(l==2){gleam(O,g*.7f,alpha(Orange,.46f));sparkle(O,.3f*g,White,-.2f,1.32f);}
    }
    static void Leak(float t,int l){
        float k=sat(t),g=1-ease(1,1.29f,t),z=k*5;
        float w=(.21f+2.13f*outq(k))*g;
        V p=Z*z;
        if(l==0){
            // Splayed projector shutter, with ragged, staggered panes of light.
            for(int i=0;i<9;i++){
                float x=(i-4)*.25f,h=.23f+.17f*Cos(i*3.72f+t*7);
                V a=p+X*(x*w)+Y*(.29f*x*g);
                V q=(X*(x*.14f)+Y*(x*.02f)+Z*.31f);
                V width=X*(.119f*w), height=Y*(h*g);
                V b=a-q*(z*.98f);
                Splice.b.put(a-width+height,alpha(Gold,.56f));
                Splice.b.put(a+width-height,alpha(Amber,.47f));
                Splice.b.put(b-width*.48f,alpha(Amber,0));
                Splice.b.put(b+width*.48f,alpha(Orange,0));Splice.b.join();
                lash(a,Y*(g*h*1.54f)+X*(.19f*g),X*.091f*g,Orange,Gold);
                lash(a,Y*(g*h*1.34f)+X*(.17f*g),X*.035f*g,Gold,White);
            }
            V blade(float u,float h){
                float x=2*u-1;
                return p+X*(w*x)+Y*((x*.27f+h*bell(u)+.082f*Sin(6*u+5*t))*g)+Z*(.052f*Cos(9*u)*g);
            }
            band(32,u=>blade(u,.192f),u=>blade(u,-.16f),Gold,Orange,5,2);
            band(32,u=>blade(u,.117f),u=>blade(u,-.081f),White,Amber,0,4);
            band(32,u=>blade(u,.21f),u=>blade(u,.173f),White,White);
            band(32,u=>blade(u,-.133f),u=>blade(u,-.192f),Amber,Wine);
            float r=g*(1-ease(.32f,.86f,t));
            card(p,X*.365f*r,Y*.207f*r,C.white,1);
        }
        if(l==1)for(int i=0;i<27;i++){
            float u=hash(i,23)*2-1,a=hash(i,5);
            V point=p+X*(u*w)+Y*((a-.5f)*1.45f*g)-Z*hash(i,3)*1.17f*g;
            if(i%3==0)sparkle(point,g*.098f,White,.18f);
            else card(point,(X+.3f*Y)*.08f*g,(Y+Z)*.053f*g,i%2==0?Gold:White,7);
        }
        if(l==2){
            gleam(p,.32f*g,alpha(Gold,.45f),w*2.7f,.11f);
            for(int i=-1;i<=1;i++)sparkle(p+(X+Y*.14f)*(w*.69f*i),.246f*g,White,.086f);
        }
    }
    static void SunHit(float t,int l){
        float g=grow(t+.018f,.18f),q=outq(t);
        if(l==0){
            for(int i=-2;i<=2;i++){
                V x=xy(.31f),y=xy(1.88f),p=x*(i*.177f*q);
                float d=g*(1-.29f*Abs(i));
                card(p,x*.064f*d,y*.58f*d,Amber,5);
                lash(p,y*.87f*d,x*.055f*d,Amber,White);
            }
            lash(O,xy(.31f)*g*.8f,xy(1.88f)*.032f*g,Gold,White);
        }
        if(l==1){sprockets(t,8,.91f,Gold,Ivory);starburst(t,9,.98f,Amber,Gold,O);}
        if(l==2){gleam(O,.412f*g,alpha(Amber,.43f));sparkle(O,g*.32f,White,.32f);}
    }
    static void Heal(float t,int l){
        float g=grow(t,.31f,.99f),r=outq(t/.34f)*(1-ease(.6f,1,t));
        if(l==0){
            for(int i=0;i<2;i++){
                V point(float u,float v){
                    float a=PI*i+u*4.91f-5.26f*t;
                    float f=ease(0,.56f,t);
                    float h=Lerp(u,1,t*t)*f;
                    return Y*(.061f+h*1.31f+v*bell(u)*g)+xz(a)*(.59f*r*(1-.71f*h));
                }
                band(26,u=>point(u,.097f),u=>point(u,-.094f),Jade,alpha(Teal,.21f),i==1?0:4,2);
                band(26,u=>point(u,.104f),u=>point(u,.073f),White,Jade);
                arc(Y*.042f,X,Z,t*3.52f+i*PI,2.59f,.66f*r,.073f*g,Jade,Teal);
            }
            ring(Y*.033f,X,Z,0,r*.52f,.39f*g,alpha(Jade,.31f),alpha(Cyan,.01f));
            for(int j=0;j<5;j++){
                float u=s(j*.062f,.62f+j*.085f,t),h=grow(u,.48f);
                V p=xz(j*2.4f)*.55f+Y*(.16f+1.38f*outq(u));
                V x=xy(.126f),y=xy(1.7f);
                card(p,x*h*.073f,y*h*.024f,Jade);card(p,x*h*.024f,y*h*.076f,White);
            }
        }
        if(l==1)for(int i=0;i<22;i++){
            float f=hash(i,12),k=s(f*.34f,.66f+f*.34f,t);
            V p=xz(i*2.4f-k*1.12f)*(.47f+.21f*f)+Y*(.13f+k*1.64f);
            float size=grow(k,.53f)*.083f;
            if(i%3==0)sparkle(p,size,White,.09f);
            else lash(p,Y*size,(X+Z*.6f)*.32f*size,Teal,Jade);
        }
        if(l==2){gleam(Y*(.17f+t*1.43f),.48f*g,alpha(Jade,.32f));gleam(Y*.065f,.27f*g,alpha(Cyan,.26f),2.11f);}
    }
    static void Shield(float t,int l,bool enemy){
        float g=grow(t,.32f),r=outq(t/.35f)*(1-.165f*ease(.56f,.98f,t)),end=1-ease(.66f,1,t);
        C mid=enemy?Violet:Blue,edge=enemy?Ivory:Sky;
        if(l==0){
            int count=enemy?6:10;
            for(int i=0;i<count;i++){
                float a=Tau*(i+.5f)/count+t*(enemy?.51f:-1.41f);
                float start=t*1.24f+i;
                V v(float u,float w){
                    float angle=a+(u-.5f)*(Tau/count)*.98f;
                    float f=w*end;
                    return xz(angle)*(.69f*r*Cos(f))+Y*((enemy?.75f:1.01f)*r*Sin(f)+.07f*g*Sin(start));
                }
                float s0=enemy?.62f:1.14f;
                if(enemy)band(4,u=>v(u,s0),u=>v(u,-s0),alpha(edge,.85f),alpha(mid,.45f),6);
                else for(int j=0;j<7;j++){
                    float hi=s0*(1-j*2f/7),lo=s0*(1-(j+1)*2f/7);
                    C glass(float lat)=>mix(alpha(Blue,.092f),alpha(Sky,.36f),Pow(Abs(lat)/s0,2));
                    band(3,u=>v(u,hi),u=>v(u,lo),glass(hi),glass(lo));
                    band(1,u=>v(u*.023f,hi),u=>v(u*.023f,lo),alpha(Sky,.31f),alpha(Cyan,.26f));
                }
                band(4,u=>v(u,s0),u=>v(u,s0-.066f),White,edge);
                band(4,u=>v(u,-s0+.07f),u=>v(u,-s0),edge,mid);
                if(enemy){
                    V p=v(.5f,.036f);V x=xz(a+PI*.5f);
                    lash(p,Y*.24f*g,x*.14f*g,Port,Violet);
                    lash(p,Y*.155f*g,x*.077f*g,Violet,White);
                }
            }
            if(!enemy){
                for(int j=0;j<3;j++){
                    V rib(float u,float off){
                        float a=Tau*j/3-4.5f*t+u*3.28f;
                        float q=((u-.5f)*1.86f+off*bell(u))*end;
                        return xz(a)*(.764f*r*Cos(q))+Y*(1.03f*r*Sin(q));
                    }
                    band(18,u=>rib(u,.11f),u=>rib(u,-.12f),Cyan,Blue,0,2);
                    band(18,u=>rib(u,.12f),u=>rib(u,.081f),White,Cyan);
                }
            }
        }
        if(l==1)for(int j=0;j<14;j++){
            float u=s(hash(j,8)*.23f,.76f+hash(j,3)*.23f,t),angle=2.4f*j-1.36f*u;
            V p=xz(angle)*.79f*r+Y*((u-.5f)*1.21f);
            sparkle(p,.108f*grow(u,.46f),j%2==0?White:edge,.23f);
        }
        if(l==2){
            gleam(O,g*.84f,alpha(mid,.17f));gleam(Y*(r*.63f),g*.29f,alpha(edge,.36f),1.52f);
        }
    }
    static void Boss(float t,int l){
        float q=outq(t/.44f),g=grow(t,.32f),end=1-ease(.56f,.994f,t);
        if(l==0){
            for(int j=-1;j<=1;j+=2){
                // Twin strips peel apart like heavy theatre curtains.
                V reel(float u,float v){
                    float h=(u-.5f)*2;
                    return X*j*(.23f+q*(1.12f+.52f*(1-h*h))+.4f*t+v*g)+
                        Y*(h*(.68f+q*.94f)*end)+Z*(Sin(5*u-5*t)*.57f);
                }
                band(24,u=>reel(u,.44f),u=>reel(u,-.37f),Port,alpha(Teal,.55f),6,2);
                band(24,u=>reel(u,-.21f),u=>reel(u,-.41f),Gold,Orange,0,3);
                band(24,u=>reel(u,-.42f),u=>reel(u,-.453f),White,Amber);
                V crest(float u,float v){
                    float a=3.34f*u-1.94f+.52f*t;
                    float r=q*(1-.32f*u)+v*bell(u)*g;
                    return X*j*(.87f+1.47f*r*Cos(a))+Y*(.18f+r*1.36f*Sin(a))+Z*(u-.51f);
                }
                band(23,u=>crest(u,.17f),u=>crest(u,-.21f),White,alpha(Blue,.26f),4);
                band(23,u=>crest(u,.19f),u=>crest(u,.15f),Gold,White);
            }
            for(int j=0;j<3;j++)arc(Y*(-.79f+q*.26f),X,Z,PI*j*.66f+t*2.73f,2.29f,2.15f*q,.21f*g,Cyan,Port,18,4);
            float h=grow(t,.17f,.43f);
            lash(O,X*h*2.72f,Y*.048f*h,Orange,Ivory);
        }
        if(l==1){
            for(int i=0;i<34;i++){
                float f=hash(i,2),u=s(.35f*f,.74f+.26f*f,t),w=grow(u,.24f)*.092f;
                V p=xz(i*2.4f-u)*(2.28f*outq(u))+Y*(1.8f*Sin(PI*u)*hash(i,5)-.73f+f*.69f);
                if(i%3==0)sparkle(p,w*1.44f,Gold,.172f);
                else card(p,xy(i+t*5)*w*1.51f,(xy(i+1.57f+t*5)+Z)*w,i%2==1?Amber:Sky,7);
            }
        }
        if(l==2){
            gleam(O,.52f*grow(t,.19f,.57f),alpha(Gold,.31f),4);
            for(int i=-1;i<=1;i+=2)sparkle(X*i*q*1.56f+Y*.86f,.31f*g,White,.26f);
        }
    }
}
