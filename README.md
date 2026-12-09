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

### Student C Update & Code Explanation 
- **Code Change:** Updated "LostFoundSystem.claim_item()" to print a formatted collection receipt immediately after "self.save_items()". 
- **How it works:** Calls "item.claim(collector)" to update status to "Claimed", saves to "found_items.txt", and displays confirmation details ("item_id", "name", "collected_by", "status"). 
  
### Student D: Full System & Integrated Code Summary

#### 1. OOP Architecture Overview
- **`FoundItem` Class:** Represents a single lost-and-found record with attributes `item_id`, `name`, `location`, `description`, `status`, and `collected_by`. Includes `display()` to format output and `claim(collector)` to prevent duplicate claims.
- **`LostFoundSystem` Class:** Manages a list (`self.items`) of `FoundItem` objects. Uses `load_items()` and `save_items()` with pipe-delimited (`|`) text storage in `found_items.txt` so records persist after restarting.
