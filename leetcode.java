//  Definition for singly-linked list.
import java.util.*;
public class leetcode {
   int val;
   ListNode next;
   leetcode() {}
   leetcode(int val) { this.val = val; }
   leetcode(int val, ListNode next) { this.val = val; this.next = next; }
}
class Solution {
    public void reorderList(ListNode head) {
        if(head==null || head.next==null) return;

        int size=0;
        ListNode temp=head;
        while(temp!=null){
            size++;
            temp=temp.next;
        }

        int half=size/2;
        temp=head;
        for(int i=0;i<half;i++){
            temp=temp.next;
        }

        Stack<ListNode> stack=new Stack<>();
        while(temp!=null){
            stack.push(temp);
            temp=temp.next;
        }

        temp=head;
        while(!stack.isEmpty()){
            ListNode node=stack.pop();
            node.next=temp.next;
            temp.next=node;
            temp=node.next;

            if(temp==node) break;
        }

        if(temp!=null) temp.next=null;
    }
}