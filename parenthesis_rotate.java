import java.util.*;
class Solution {
    public int solution(String s) {
        StringBuilder sb = new StringBuilder(s);
        int count = 0;
        for(int i=0;i<sb.length();i++){
            if(check(sb)){
                count++;
            }
                sb.append(sb.charAt(0));
                sb.deleteCharAt(0);
        }
        
        return count;
    }
    public boolean check(StringBuilder sb){
        Deque<Character> stack = new ArrayDeque<>();
        Map<Character,Character> pairs = Map.of(')','(',']','[','}','{');
        int len = sb.length();
        for(int i=0;i<len;i++){
            char c = sb.charAt(i);
            if(c=='('||c=='{'||c=='['){
                stack.push(c);
            }else{
                if(stack.isEmpty()||stack.pop()!= pairs.get(c))
                    return false;
            }
        }
        return stack.isEmpty();
    }
}
