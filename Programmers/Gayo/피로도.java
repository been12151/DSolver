class Solution {
    int answer = 0;
    boolean[] visited;
    public int solution(int k, int[][] dungeons) {
        visited = new boolean[dungeons.length];
        dfs(0, dungeons, k, 0);
        
        return answer;
    }
    
    public void dfs(int depth, int[][] dungeons, int k, int cnt){
        answer = Math.max(answer, cnt);
        
        for(int i=0; i<dungeons.length; i++){
            if(dungeons[i][0]<=k && dungeons[i][1]<=k && visited[i]==false){
                visited[i] = true;
                dfs(depth, dungeons, k-dungeons[i][1], cnt+1);
                visited[i] = false;
            }
        }
    }
}