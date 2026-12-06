class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combos = []
        self.get_all_combos(nums, target, combos, [])

        return combos
    
    def get_all_combos(self, nums, target, all_combos, current_combo):
        if target == 0:
            all_combos.append(current_combo.copy())
            return
        elif target < 0:
            return
        
        for n in nums:
            if current_combo and n > current_combo[-1]:
                continue
            current_combo.append(n)
            self.get_all_combos(nums, target - n, all_combos, current_combo)
            current_combo.pop()
        