class Solution {
public:
    string mergeAlternately(string word1, string word2) {
        string ans;
        int i = 0;
        int j = 0;
        bool turn = true;

        while (i < word1.size() && j < word2.size()) {
            if (turn) {
                ans.push_back(word1[i++]);
                turn = !turn;
            }  
            else {
                ans.push_back(word2[j++]);
                turn = !turn;
            }  
        }

        while (i < word1.size()) {
            ans.push_back(word1[i++]);
        }

        while (j < word2.size()) {
            ans.push_back(word2[j++]);
        }

        return ans;
    }
};