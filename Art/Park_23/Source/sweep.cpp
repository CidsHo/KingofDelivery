// Find the minimum distance to clipped mesh solids along each continuous route segment.
// Reads world-space float3 triangles and their object IDs, as written by readback.py.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
struct P{double x,y,z; P operator+(P b)const{return{x+b.x,y+b.y,z+b.z};}
 P operator-(P b)const{return{x-b.x,y-b.y,z-b.z};}
 P operator*(double t)const{return{x*t,y*t,z*t};}};
double cross(P a,P b){return a.x*b.y-a.y*b.x;}
double dot(P a,P b){return a.x*b.x+a.y*b.y;}
int clip(P*in,int n,P*out,double z,int sign){
 int m=0;
 for(int i=0;i<n;i++){
  auto a=in[(i+n-1)%n],b=in[i];
  bool ka=sign*(a.z-z)>=0,kb=sign*(b.z-z)>=0;
  if(ka!=kb)out[m++]=a+(b-a)*((z-a.z)/(b.z-a.z));
  if(kb)out[m++]=b;
 }
 return m;
}
double near_t(P a,P b,P p){auto v=b-a;return clamp(dot(p-a,v)/max(1e-18,dot(v,v)),0.,1.);}
struct Section {
 P a{},b{}; double best=4.,time=0;int owner=-1;long long seen=-1;
 void test(P p,P q,double t,int id){
  const auto d=p-q;
  double val=dot(d,d);
  if(val<best){best=val;time=t;owner=id;}
 }
 void edge(P u,P v,int id){
  auto e=v-u,d=b-a;
  double den=cross(d,e);
  if(abs(den)>1e-15){
   double t=cross(u-a,e)/den,k=cross(u-a,d)/den;
   if(t>=0&&t<=1&&k>=0&&k<=1){best=0;time=t;owner=id;return;}
  }
  double t=near_t(a,b,u);test(a+d*t,u,t,id);
  test(a,u+e*near_t(u,v,a),0,id);test(b,u+e*near_t(u,v,b),1,id);
 }
 void intersect(P*p,int n,int id){
  if(best<=0)return;
  bool pos=false,neg=false;double area=0;
  for(int j=0;j<n;j++){
   auto u=p[j],v=p[(j+1)%n];
   double c=cross(v-u,a-u);area+=cross(u-p[0],v-p[0]);pos|=c>1e-11;neg|=c<-1e-11;
   edge(u,v,id);
  }
  if(abs(area)>1e-10&&(!pos||!neg)){best=0;time=0;owner=id;}
 }
};
const int N=260;
vector<int> cells[N*N];
int index2(double p){return clamp(int(floor(p*.5))+N/2,0,N-1);}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 FILE*geo=fopen(argv[1],"rb"),*ids=fopen(argv[2],"rb");if(!geo||!ids)return 2;
 vector<Section> list;Section s;
 while(cin>>s.a.x>>s.a.y>>s.b.x>>s.b.y){
  P d=s.b-s.a;int k=1+int(sqrt(dot(d,d))/.51);
  for(int i=0;i<=k;i++){
   P u=s.a+d*(double(i)/k);
   for(int y=index2(u.y-2.4);y<=index2(u.y+2.4);y++)for(int x=index2(u.x-2.4);x<=index2(u.x+2.4);x++){
    auto& cell=cells[y*N+x];if(cell.empty()||cell.back()!=(int)list.size())cell.push_back(list.size());
   }
  }
  list.push_back(s);
 }
 struct F{float x,y,z;}; F data[3]; int id; long long ii=0;
 while(fread(data,sizeof(F),3,geo)==3){
  if(fread(&id,sizeof(int),1,ids)!=1)return 3;
  ++ii;
  if(max({data[0].z,data[1].z,data[2].z})<.205||min({data[0].z,data[1].z,data[2].z})>1.85)continue;
  P a[9],c[9];for(int j=0;j<3;j++)a[j]={data[j].x,data[j].y,data[j].z};
  int n=clip(a,3,c,.205,1);n=clip(c,n,a,1.85,-1);
  if(!n)continue;
  int x0=N,x1=0,y0=N,y1=0;
  for(int i=0;i<n;i++){
   int x=index2(a[i].x),y=index2(a[i].y);x0=min(x,x0);x1=max(x,x1);y0=min(y,y0);y1=max(y,y1);
  }
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)for(int i:cells[y*N+x]){
   auto&r=list[i];if(r.seen==ii)continue;r.seen=ii;r.intersect(a,n,id);
  }
 }
 cout<<setprecision(12);
 for(auto&r:list)cout<<sqrt(r.best)<<" "<<r.time<<" "<<r.owner<<"\n";
 cerr<<ii<<" triangles, "<<list.size()<<" segments\n";
}
