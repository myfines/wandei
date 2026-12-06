// Exact finite-clock coalescence graph and maximum uniform-marginal matching.
#include <iostream>
#include <unordered_map>
#include <random>
#include <array>
#include <limits>
#include <cassert>
#include <algorithm>
using namespace std; using U=unsigned long long;
U step(U n,int sign){
    if(n%2)assert(n<=(numeric_limits<U>::max()-1)/3);
    return n%2?(3*n+sign)/2:n/2;
}
bool augment(int b,const array<U,64>& e,array<int,64>& match,U& seen){
    U c=e[b]&~seen;
    while(c){
        int a=__builtin_ctzll(c);U bit=1ULL<<a;c&=c-1;
        if(seen&bit)continue;
        seen|=bit;
        if(match[a]<0||augment(match[a],e,match,seen)){match[a]=b;return true;}
    }
    return false;
}
int main(){
    const int trials=500,H=64;
    for(int sign:{1,-1})for(int k:{16,20,24})for(int factor:{3,5,8}){
        mt19937_64 rng(20261206+k);U X=1ULL<<k;int h=k*factor;
        long long cnt=0,any=0,perfect=0;
        for(int t=0;t<trials;t++){
            U a=X+(rng()%(X/H))*H,b=X+(rng()%(X/H))*H;
            unordered_map<U,U>A;A.reserve(H*(h+1));
            for(int s=0;s<H;s++){
                U x=a+s;
                for(int j=0;j<=h;j++){
                    U &m=A[x];U bit=1ULL<<s;
                    if(m&bit)break;
                    m|=bit;x=step(x,sign);
                }
            }
            array<U,64> e{};
            for(int s=0;s<H;s++){
                U x=b+s;
                for(int j=0;j<=h;j++){
                    auto it=A.find(x);if(it!=A.end())e[s]|=it->second;
                    x=step(x,sign);
                }
            }
            array<int,64>match;match.fill(-1);int z=0;
            for(int s=0;s<H;s++){U seen=0;z+=augment(s,e,match,seen);}
            cnt+=z;any+=z>0;perfect+=z==H;
        }
        cout<<sign<<' '<<k<<' '<<factor<<' '<<any<<' '<<cnt<<' '<<perfect<<endl;
    }
}
