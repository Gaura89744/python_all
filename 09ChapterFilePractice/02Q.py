# class Solution {
# public:
#     vector<int> searchRange(vector<int>& nums, int target) {
#         int n=nums.size();
#         if(nums.size()==0) return {-1,-1};
#         int first=-1;
#         int second=-1;
#         first=lower_bound(nums.begin(),nums.end(),target)-nums.begin();
#         if(first==nums.size()){
#           return {-1,-1};
#         }
#         second=upper_bound(nums.begin(),nums.end(),target)-nums.begin();
#         if(second==nums.size()) return {first,n-1};
#         while(second>0&&nums[second]==nums[second-1]) second--;
#         second=second-1;
#         if(nums[first]!=target) return {-1,-1};
#          return {first,second};
#     }
# };
import random
def game():
  print("You are playing a game")
  score=random.randint(1,165)
  with open("hiscore.txt") as f:
    hiscore=f.read()
    if(hiscore!=""):
      hiscore=int(hiscore)
    else:
      hiscore=0
  print(f"your score is {score}")
  if(score>hiscore):
    with open("hiscore.txt","w") as f:
      f.write(str(score))
  return score

game()

