import java.util.*;

class Solution {
    public int solution(String s) {
        int answer = 0;
        int len = s.length();
        
        if (len % 2 != 0) {
            return 0;
        }
        
        for(int i=0; i<len; i++){
            String rotated = s.substring(i) + s.substring(0, i);
            if(isRight(rotated)){
                answer++;
            }
        }
        
        return answer;
    }
    
    public boolean isRight(String s){
        Deque<Character> st = new ArrayDeque<>();
        
        for(char c:s.toCharArray()){
            if(c=='(' || c == '{' || c == '['){
                st.push(c);
            }
            else {
                if(st.isEmpty()) return false;
                
                char top = st.pop();
                if(c==')' && top!='(') return false;
                if(c=='}' && top!='{') return false;
                if(c==']' && top!='[') return false;
            }
        }
        return st.isEmpty();
    }
}