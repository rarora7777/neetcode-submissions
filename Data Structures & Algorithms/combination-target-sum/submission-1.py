class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combos = []
        nums.sort()
        if target < nums[0]:
            return []

        self.get_all_combos(nums, target, 0, combos, [])

        return combos
    
    def get_all_combos(self, nums, target, i, all_combos, current_combo):
        if target == 0:
            all_combos.append(current_combo.copy())
            return
        
        for j in range(i, len(nums)):
            if nums[j] > target:
                return
            current_combo.append(nums[j])
            self.get_all_combos(nums, target - nums[j], j, all_combos, current_combo)
            current_combo.pop()
        