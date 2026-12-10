class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices) {
        let l  = 0,r = (prices.length-1);
        let res = 0;
        let leftMin = prices[0],rightMax = prices[prices.length-1]
        while(l<r && prices.length>2){
           
           if(leftMin>prices[l+1]){
            leftMin = prices[l+1];
           }
            l++;
          
            if(rightMax<prices[r-1]){
            rightMax = prices[r-1];
           }
           r--;
            
          console.log(rightMax,leftMin)
        }
        return Math.max(rightMax-leftMin,0)
    }
}
