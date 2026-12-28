#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int main(){
 vector<pair<int,int>> edges;for(int p=1;p<=7;p++)for(int l=1;l<=7;l++)if(!(__builtin_popcount(p&l)&1))edges.emplace_back(p-1,l-1);
 vector<array<int,3>> perms;array<int,3> a{0,1,2};do{perms.push_back(a);}while(next_permutation(a.begin(),a.end()));
 int cot[]={10,11,13,14,16,17,19,20};
 const pair<int,int> rows[]={{8,22},{1834,22},{3,22},{112,22},{44,23},{393430,23},{126,23},{144531,23},{1384,24},{387898,24},{4014,24},{171886,24}};
 for(auto [row,expected]:rows){
  int code[21]={},tmp=row;for(int e:cot){code[e]=tmp%6;tmp/=6;}
  uint32_t N[21]={};for(int e=0;e<21;e++){auto [p,l]=edges[e];for(int t=0;t<3;t++)N[3*l+perms[code[e]][t]]|=1u<<(3*p+t);}
  int best=0;uint32_t arg=0;
  for(uint32_t mask=0;mask<(1u<<21);mask++){
   int z=0;uint32_t one=0;
   for(auto adj:N){auto s=mask&adj;if(!s)z++;else if(__builtin_popcount(s)==1)one|=s;}
   int sc=__builtin_popcount(mask)+z+__builtin_popcount(one);
   if(sc>best){best=sc;arg=mask;}
  }
  assert(best==expected);cout<<row<<" "<<best<<" "<<arg<<"\n";
 }
}
