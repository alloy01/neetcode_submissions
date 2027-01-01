class Solution {
public:
    bool isPalindrome(string s, int i, int j) {
        while (i < j) {
            if (s[i] == s[j]) {
                i++;
                j--;
            }
            else {
                return false;
            }
        }

        return true;
    }

    bool validPalindrome(string s) {
        int n = s.size();
        int left = 0;
        int right = n - 1;

        while (left < right) {
            if (s[left] == s[right]) {
                left++;
                right--;
            }
            else {
                return isPalindrome(s, left, right - 1) || isPalindrome(s, left + 1, right); 
            }
        }

        return true;
    }
};