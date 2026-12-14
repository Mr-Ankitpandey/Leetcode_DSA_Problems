/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var subarraySum = function(nums, k) {
    const map = new Map()
    map.set(0, 1)

    let leftSum = 0
    let ans = 0

    for (let i = 0; i < nums.length; i++) {
        leftSum += nums[i]
        if (map.has(leftSum - k)) {
            ans += map.get(leftSum - k)
        }
        map.set(leftSum, (map.get(leftSum) || 0) + 1)
    }

    return ans
};
