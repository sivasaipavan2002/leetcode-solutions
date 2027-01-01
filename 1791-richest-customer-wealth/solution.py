class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        sums = []
        for customer in accounts:
            value = sum(customer)
            sums.append(value)
        return max(sums)
    
        