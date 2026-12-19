class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices) {
        let i = 0;
        let j = 1;
        let max_profit = 0;
        while(j<prices.length){
            if(prices[j]<=prices[i]){
                i=j;
            }else{
            let profit = prices[j] - prices[i];
            max_profit = Math.max(profit, max_profit);
        }
        j++;
    }
        return max_profit;
    }
}
