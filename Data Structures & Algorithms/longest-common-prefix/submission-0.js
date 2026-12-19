class Solution {
    /**
     * @param {string[]} strs
     * @return {string}
     */
    longestCommonPrefix(strs) {
        let prefix = strs[0];

    for(let i=1; i<strs.length; i++){
        let m = 0;
        let n = 0;
        let new_prefix = "";
        while(m < Math.min(prefix.length, strs[i].length)){
            if(prefix[m]==strs[i][n]){
               new_prefix = new_prefix.concat(prefix[m]);
            }else{
                break;
            }
            m++;
            n++;
        }
        prefix = new_prefix;
    }

    return prefix;
    
    }
}
