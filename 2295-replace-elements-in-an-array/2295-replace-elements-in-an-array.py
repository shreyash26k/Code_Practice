class Solution(object):

  def arrayChange(self, nums, operations):
    """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
    pos = {}
    for j in range(len(nums)):
      pos[nums[j]] = j

    for i in range(len(operations)):
      old_val = operations[i][0]
      new_val = operations[i][1]
      idx = pos[old_val]
      nums[idx] = new_val
      del pos[old_val]
      pos[new_val] = idx

    return nums
