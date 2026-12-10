class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices) {
        let l  = 0,r = (prices.length-1);
        let res = 0;
        let leftMin = prices[0],rightMax = prices[prices.length-1]
        while(l+1<r){
            l++;
           if(leftMin>prices[l]){
            leftMin = prices[l];
           }
           r--;
            if(rightMax<prices[r]){
            rightMax = prices[r];
           }
          
        }
        return Math.max(rightMax-leftMin,0);
    }
}
