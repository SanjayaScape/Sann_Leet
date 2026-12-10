class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode head = new ListNode(0);
        ListNode err = head;
        int carry = 0;
        int val1, val2;
        while (l1 != null || l2 != null || carry == 1) {
            val1 = (l1 == null) ? 0 : l1.val;
            val2 = (l2 == null) ? 0 : l2.val;
            int answer = val1 + val2 + carry;
            if (answer > 9) {
                carry = 1;
                answer = answer % 10;
            } else {
                carry = 0;
            }
            err.next = new ListNode(answer);
            err = err.next;
            if (l1 != null) {
                l1 = l1.next;
            }
            if (l2 != null) {
                l2 = l2.next;
            }
        }
        return head.next;
    }
}