class Solution {
public:
    int firstMatchingIndex(string s) {
        int end=s.length()-1;
        int start=0;
        while(start<=end){
            if(s[start]==s[end])return start;
            else {
                start++;
                end--;
            }
        }
        return -1;
    }
};