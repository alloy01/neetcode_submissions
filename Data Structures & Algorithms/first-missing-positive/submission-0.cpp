class Solution {
public:
    int firstMissingPositive(vector<int>& nums) {
        unordered_set<int> sett(nums.begin(), nums.end());
        int target = 1;
        while (sett.find(target) != sett.end()) {
            target++;
        }

        return target;
    }
};