# backtracking solution

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res,path = [],[]

        def backtracking(i):

            # -- ya es una solucion? todas son soluciones en el ultimo nivel --
            if i == len(nums):
                res.append(path[:])
                return # devolvemos para no seguir iterando ya llegamos al fondo

            # -- recorrer las opciones disponibles - agregar o no agregar --
            # opcion 1 - agregar el numero
            path.append(nums[i])    
            backtracking(i+1)

            path.pop() # remover el cambio
            
            # no agregar el numero
            backtracking(i+1)

        backtracking(0) # definimos directamente i = 0
        return res
            