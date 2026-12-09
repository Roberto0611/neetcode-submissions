# backtracking solution

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res,path = [],[]

        def backtracking(nums,i):

            # -- ya es una solucion? todas son soluciones en el ultimo nivel --
            if i == len(nums):
                res.append(path[:])

            # comprobar que aun podemos seguir iterando
            if i >= len(nums):
                return

            # -- recorrer las opciones disponibles - agregar o no agregar --
            # opcion 1 - agregar el numero
            path.append(nums[i])
            backtracking(nums,i+1)

            path.pop() # remover el cambio
            
            # no agregar el numero
            backtracking(nums,i+1)
        i = 0   
        backtracking(nums,i)
        return res
            