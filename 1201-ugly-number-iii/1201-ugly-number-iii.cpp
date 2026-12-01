class Solution {
public:
    long long gcd(long long x, long long y) {
        while(y!=0) {
            long long temp=x%y;
            x=y;
            y=temp;
        }
        return x;
    }

    long long lcm(long long x, long long y) {
        return (x/gcd(x,y))*y;
    }

    int nthUglyNumber(int n, int a, int b, int c) {
        long long start=min({a,b,c});
        long long low=start;
        long long high=2000000000;

        long long ab=lcm(a,b);
        long long bc=lcm(b,c);
        long long ac=lcm(a,c);
        long long abc=lcm(ab,c);

        while(low<high) {
            long long mid=low+(high-low)/2;
            long long count=(mid/a)+(mid/b)+(mid/c)-(mid/ab)-(mid/bc)-(mid/ac)+(mid/abc);

            if(count<n) {
                low=mid+1;
            } else {
                high=mid;
            }
        }

        return (int)low;
    }
};