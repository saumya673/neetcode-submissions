class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> map = new HashMap<>();

        for (String s : strs) {
            // 1) build a 26-length letter count
            int[] count = new int[26];
            for (char c : s.toCharArray()) {
                count[c - 'a']++;
            }

            // 2) serialize count[] into a string key (e.g. "#1#0#2#0…")
            StringBuilder keyBuilder = new StringBuilder();
            for (int freq : count) {
                keyBuilder.append('#').append(freq);
            }
            String key = keyBuilder.toString();

            // 3) bucket the original string under this key
            map.computeIfAbsent(key, k -> new ArrayList<>()).add(s);
        }

        // 4) collect all buckets
        return new ArrayList<>(map.values());
    }
}
