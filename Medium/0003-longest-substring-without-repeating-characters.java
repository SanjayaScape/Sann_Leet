class Solution {
    public int lengthOfLongestSubstring(String s) {
        char[] Counted = new char[s.length()];
        int start = 0;
        int max = 0;
        for(int i = 0; i < s.length(); i++) {
            for (int j = start; j < i; j++) {
                if (Counted[j] == s.charAt(i)) {
                    start = j + 1;
                    break;
                }
            }
            Counted[i] = s.charAt(i);
            if (i - start + 1 > max ) {
                max = i - start + 1;
            }
        }
        return max;
    }
}