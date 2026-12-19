class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
            if(s.length !== t.length) return false;

    let alphabets = new Array(26).fill(0);

    for(let i=0; i<s.length; i++){
        let a = 'a'.charCodeAt(0);
        let index = s.charCodeAt(i) - a; 
        alphabets[index]++;
    }

    for(let i=0; i<t.length; i++){
        let a = 'a'.charCodeAt(0);
        let index = t.charCodeAt(i) - a; 
        alphabets[index]--;
    }

    for(let i=0; i<alphabets.length; i++){
        if(alphabets[i]!==0) return false;
    }

    return true;
    }
}
