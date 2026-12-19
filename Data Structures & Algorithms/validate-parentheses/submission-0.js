class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        let stack_s= [];
    let stack_t = [];

    for(let i=0; i<s.length; i++){
        stack_s.push(s.charAt(i));
    }

    while(stack_s.length !=0){
        if(stack_s[stack_s.length - 1] === ')' || stack_s[stack_s.length - 1] === ']' || stack_s[stack_s.length - 1] === '}'){
            let remove_s_top = stack_s.pop();
            stack_t.push(remove_s_top);
        }else if(stack_s[stack_s.length - 1] === '(' && stack_t[stack_t.length - 1] === ')'){
            stack_s.pop();
            stack_t.pop();
        }else if(stack_s[stack_s.length - 1] === '[' && stack_t[stack_t.length - 1] === ']'){
            stack_s.pop();
            stack_t.pop();
        }else if(stack_s[stack_s.length - 1] == '{' && stack_t[stack_t.length - 1] == '}'){
            stack_s.pop();
            stack_t.pop();
        }else{
            return false;
        }
    }
    if(stack_s.length == 0 && stack_t.length == 0){
        return true;
    }else{
        return false;
    }
    }
}
