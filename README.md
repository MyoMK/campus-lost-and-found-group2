# campus-lost-and-found-group2
this is for ict student sample project 
##Student A Update & Code Explanation
-Code Change: Updated LostFoundSystem.view_items() to print Total Found Items:
{len(self.items)} after listing all items.
-How it works: self.items stores all FoundItem objects in a python list,and len(self.items) counts the total records dynamically.

###Student B Update & Code Explanation
-Code Change: Updated LostFoundSystem.view_by_status() with a `count`
variable to track and display the number of matching items.
-How it works: Loops through `self.items`, increments `count` whenever `item.status == status`, and prints `Total <Status> items: <count>`.