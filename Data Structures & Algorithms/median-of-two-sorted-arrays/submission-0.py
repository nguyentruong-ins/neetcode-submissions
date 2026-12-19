class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        new_list = []

        i_1,i_2 = 0,0

        while i_1 < len(nums1) or i_2 < len(nums2):
            j_1 = i_1 if i_1 < len(nums1) else None
            j_2 = i_2 if i_2 < len(nums2) else None

            current_value_1 = nums1[j_1] if j_1 is not None else None
            current_value_2 = nums2[j_2] if j_2 is not None else None

            current_min = None
            is_first = None
            
            if current_value_1 is not None and current_value_2 is not None:
                current_min = min(current_value_1, current_value_2)
                is_first = current_min == current_value_1

                if is_first:
                    i_1 += 1
                else:
                    i_2 += 1
            elif current_value_1 is None:
                current_min = current_value_2
                i_2 += 1
            else:
                current_min = current_value_1
                i_1 += 1

            new_list.append(current_min)

        length = len(new_list)
        
        if length % 2 == 0:
            return (new_list[length // 2] + new_list[length // 2 - 1]) / 2
        else:
            return new_list[length // 2] 

