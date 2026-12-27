// Weighted 8-way shortest paths with corner-cut prevention. One solve covers all approaches.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <queue>
#include <functional>
using namespace std;
int main(int argc,char**argv){
 int W=2250,H=1750,N=H*W,K=atoi(argv[1]);
 vector<float> w(N),d(N,1e12); vector<int> p(N,-1);
 if(fread(w.data(),sizeof(float),N,stdin)!=N||K<0||K>=N||w[K]==0)return 1;
 using Node=pair<float,int>;
 priority_queue<Node,vector<Node>,greater<Node>> q;
 d[K]=0;p[K]=K;q.emplace(0,K);
 while(!q.empty()){
  auto [du,u]=q.top();q.pop();if(du>d[u])continue;
  for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){
   int v=u+dy*W+dx;
   if(!w[v]||!w[u+dy*W]||!w[u+dx]||v==u)continue;
   float dv=du+(dx*dy?0.70710678f:0.5f)*(w[u]+w[v]);
   if(dv<d[v]){d[v]=dv;p[v]=u;q.emplace(dv,v);}
  }
 }
 fwrite(p.data(),sizeof(int),N,stdout);
}
