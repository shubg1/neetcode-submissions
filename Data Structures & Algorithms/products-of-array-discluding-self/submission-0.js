class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    productExceptSelf(nums) {
        let response = [];
        let prefix = 1;
        for (let i=1; i<nums.length; i++ ){
           prefix = prefix * nums[i-1];
           response[i] = prefix;
           console.log(response);
            
         
        }

    }
}
