import java.util.*;

// Definition for singly-linked list.
public class ListNode {
    int val;
    ListNode next;

    ListNode() {}

    ListNode(int val) {
        this.val = val;
    }

    ListNode(int val, ListNode next) {
        this.val = val;
        this.next = next;
    }

    // MAIN METHOD
    public static void main(String[] args) {
        // Create linked list 1->2->3->4
        ListNode head = new ListNode(1);
        head.next = new ListNode(2);
        head.next.next = new ListNode(3);
        head.next.next.next = new ListNode(4);

        Solution sol = new Solution();
        sol.reorderList(head);

        // Print list
        ListNode temp = head;
        while(temp != null){
            System.out.print(temp.val + " ");
            temp = temp.next;
        }
    }
}

class Solution {
    public void reorderList(ListNode head) {
        if(head == null || head.next == null) return;

        int size = 0;
        ListNode temp = head;
        while(temp != null){
            size++;
            temp = temp.next;
        }

        int half = size / 2;
        temp = head;
        for(int i = 0; i < half; i++){
            temp = temp.next;
        }

        Stack<ListNode> stack = new Stack<>();
        while(temp != null){
            stack.push(temp);
            temp = temp.next;
        }

        temp = head;
        while(!stack.isEmpty()){
            ListNode node = stack.pop();
            node.next = temp.next;
            temp.next = node;
            temp = node.next;

            if(temp == node) break;
        }

        if(temp != null) temp.next = null;
    }
}