import java.util.*;
class Solution {
    boolean solution(String s) {
        boolean answer = true;
        Deque<Character> parenthesis = new ArrayDeque<>();
        Map<Character,Character> pair = Map.of(')','(');
        for(char c : s.toCharArray()){
            if(c=='('){
                parenthesis.push(c);
            }else{
                if(parenthesis.isEmpty() || pair.get(c)!=parenthesis.pop()){
                    return false;
                }
            }
        }
        return parenthesis.isEmpty();
    }
}
