

class TweetNode:

    def __init__(self,tweetId,time_stamp):
        self.tweetId = tweetId
        self.time_stamp = time_stamp
        self.next = None

import heapq

class Twitter:

    def __init__(self):
        
        # use the id : set()
        self.user2folloee = {i:{i} for i in range(501) }
        # use the id: node
        self.user2tweet = {}
        self.time_stamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time_stamp+=1
        tweet = TweetNode(tweetId,self.time_stamp)
        
        if userId not in self.user2folloee:
            self.user2folloee[userId] = {userId}
        else:
            self.user2folloee[userId].add(userId)

        if userId not in self.user2tweet.keys():
            self.user2tweet[userId] = tweet
        else:
            prev = self.user2tweet[userId]  
            tweet.next = prev
            self.user2tweet[userId] = tweet        

    def getNewsFeed(self, userId: int) -> List[int]:
        
        
        followee = self.user2folloee.get(userId,[])
        out_list = []
        
        heapq.heapify(out_list)


        for id_ in followee:
            tweet = self.user2tweet.get(id_,None)
            if tweet is not None:
                heapq.heappush(out_list,(-tweet.time_stamp,id_,tweet))

        res = []
        
        while len(res)<10 and len(out_list)>0:
            neg_time,id_, node = heapq.heappop(out_list)
            res.append(node.tweetId)

            if node.next is not None:
                heapq.heappush(out_list,(-node.next.time_stamp,id_,node.next))
        
        return res
        


    def follow(self, followerId: int, followeeId: int) -> None:
        
        if followerId not in self.user2folloee.keys():
            self.user2folloee[followerId] = {followeeId}
        else:
            self.user2folloee[followerId].add(followeeId)



    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.user2folloee[followerId].discard(followeeId)

