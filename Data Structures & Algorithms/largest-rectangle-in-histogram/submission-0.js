class Solution {
    /**
     * @param {number[]} heights
     * @return {number}
     */
    largestRectangleArea(heights) {
        let maxArea  = 0;
        const stack  = [];

        for(let i = 0; i< heights.length;i++){
            let start = i;
            while(stack.length>0 && stack[heights.length-1][1]>heights[i]){
                const [index,height] = stack.pop();
                maxArea = Math.max(maxArea, height * (i - index))
            }
            stack.push([start,heights[i]])
        }

    }
}
