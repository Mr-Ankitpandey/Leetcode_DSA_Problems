/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumAverageDifference = function(nums) {
    let arrSum = 0
    let n = nums.length
    let idx = 0
    for(let i=0; i<nums.length; i++){
        arrSum+=nums[i]
    }
    let currLeftSum = 0
    let rightSum = 0
    let minDiff = Infinity
    for(let i=0; i<nums.length; i++){
        currLeftSum = currLeftSum + nums[i]
        rightSum = arrSum - currLeftSum

        let leftAverage = Math.floor(currLeftSum/(i+1))
        let rightAverage = i=== n-1 ? 0 : Math.floor(rightSum/(n-i-1))

        let absoluteDiff = Math.abs(leftAverage - rightAverage)

        if(absoluteDiff < minDiff){
            minDiff = absoluteDiff
            idx = i
        }
    }
    return idx
};
