// World XY scan conversion for street-level headroom and ground coverage, in 10 cm cells.
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
struct V{double x,y,z;};
const int W=4500,H=3500;
vector<unsigned char> img(W*H,0);
int zclip(V *src,int n,V* dst,double z,int sign){
 int k=0;
 if(n)for(int i=0;i<n;i++){
 V a=src[(i+n-1)%n],b=src[i];
 bool A=sign*(a.z-z)>=0,B=sign*(b.z-z)>=0;
 if(A!=B){double t=(z-a.z)/(b.z-a.z);dst[k++]={a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,z};}
 if(B)dst[k++]=b;
 }return k;
}
void poly(V* v,int n,unsigned char flag){
 if(!n)return;
 double lo=1.e6,hi=-1.e6;
 for(int i=0;i<n;i++){lo=min(lo,v[i].y);hi=max(hi,v[i].y);}
 for(int y=max(0,int(floor(lo)));y<=min(H-1,int(floor(hi)));y++){
 double xl=1e6,xh=-1e6;
 for(int j=0;j<n;j++){
 V a=v[j],b=v[(j+1)%n];if(a.y>b.y)swap(a,b);
 if(a.y>y+1||b.y<y)continue;
 if(a.y==b.y){xl=min(xl,min(a.x,b.x));xh=max(xh,max(a.x,b.x));continue;}
 double s=(b.x-a.x)/(b.y-a.y);
 double start=a.x+max(0.,y-a.y)*s,end=b.x-max(0.,b.y-y-1)*s;
 xl=min(xl,min(start,end));xh=max(xh,max(start,end));}
 for(int x=max(0,int(floor(xl)));x<=min(W-1,int(floor(xh)));x++)img[x+y*W]|=flag;
 }}
int main(int argc,char**argv){
 FILE *f=fopen(argv[1],"rb");float v[9];
 while(fread(v,sizeof(v),1,f)==1){
 V a[3],b[8],c[8];double mn=100,mx=-100;
 for(int i=0;i<3;i++){a[i]={(v[i*3]+225.)*10.,(175.-v[i*3+1])*10.,v[3*i+2]};mn=min(mn,a[i].z);mx=max(mx,a[i].z);}
 if(mn<.156&&mx>-.145){if(mx<.156&&mn>-.145)poly(a,3,1);else {int k=zclip(a,3,b,-.145,1);poly(c,zclip(b,k,c,.156,-1),1);}}
 if(mx>.205&&mn<2.04){int k=zclip(a,3,b,.205,1);poly(c,zclip(b,k,c,2.04,-1),2);}
 if(mx>.061&&mn<.205)poly(a,3,4);
 }
 fclose(f);FILE*o=fopen(argv[2],"wb");fwrite(img.data(),1,img.size(),o);fclose(o);
}
