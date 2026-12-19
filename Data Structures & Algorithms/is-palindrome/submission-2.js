class Solution {
  isAlphabet(ch){
        const c = ch.toLowerCase();
        // now treat 0–9 as valid too
        if ((c >= "a" && c <= "z") || (c >= "0" && c <= "9")) {
            return true;
        }
        return false;
    }

  /**
   * @param {string} s
   * @return {boolean}
   */
  isPalindrome(s) {
    // empty or single-char is always a palindrome
    if (s.length === 0 || s.length === 1) {
      return true;
    }

    // --- fixed length == 2 case ---
    if (s.length === 2) {
      const x = s.charAt(0);
      const y = s.charAt(1);

      // if both are non-letters, e.g. "!!", it's a palindrome
      if (!this.isAlphabet(x) && !this.isAlphabet(y)) {
        return true;
      }
      // if exactly one is non-letter (skip it), the other alone is a palindrome
      if (!this.isAlphabet(x) || !this.isAlphabet(y)) {
        return true;
      }
      // both are letters: compare them
      return x.toLowerCase() === y.toLowerCase();
    }
    // --- end fix ---

    let i = 0;
    let j = s.length - 1;
    while (i < j) {
      if (!this.isAlphabet(s.charAt(i)) && this.isAlphabet(s.charAt(j))) {
        i++;
      } else if (this.isAlphabet(s.charAt(i)) && !this.isAlphabet(s.charAt(j))) {
        j--;
      } else if (!this.isAlphabet(s.charAt(i)) && !this.isAlphabet(s.charAt(j))) {
        i++;
        j--;
      } else {
        if (s.charAt(i).toLowerCase() !== s.charAt(j).toLowerCase()) {
          return false;
        } else {
          i++;
          j--;
        }
      }
    }
    return true;
  }
}
