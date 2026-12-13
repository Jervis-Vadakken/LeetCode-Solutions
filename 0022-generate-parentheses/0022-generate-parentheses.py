class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []
        
        def backtrack(current: str, open_count: int, close_count: int):
            # Base case: we have used all n open and n close parentheses
            if len(current) == 2 * n:
                result.append(current)
                return
            
            # Rule 1: We can add an open parenthesis if we haven't used all n
            if open_count < n:
                backtrack(current + "(", open_count + 1, close_count)
                
            # Rule 2: We can add a close parenthesis only if it matches an unclosed open one
            if close_count < open_count:
                backtrack(current + ")", open_count, close_count + 1)
                
        backtrack("", 0, 0)
        return result
        