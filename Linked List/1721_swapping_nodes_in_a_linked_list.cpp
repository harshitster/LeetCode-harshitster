/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        ListNode* frontNode = nullptr, *endNode = nullptr;
        ListNode* currentNode = head;

        int length = 0;
        while(currentNode) {
            length += 1;

            if(endNode != nullptr) {
                endNode = endNode -> next;
            }

            if(length == k) {
                frontNode = currentNode;
                endNode = head;
            } 
            currentNode = currentNode -> next;
        }

        int temp = frontNode -> val;
        frontNode -> val = endNode -> val;
        endNode -> val = temp;

        return head;
    }
};