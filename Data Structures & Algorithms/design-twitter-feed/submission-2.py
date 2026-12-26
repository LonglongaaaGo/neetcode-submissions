

class TweetNode:

    def __init__(self,tweetId,time_stamp):
        self.tweetId = tweetId
        self.time_stamp = time_stamp
        self.next = None


class Twitter:

    def __init__(self):
        
        # use the id : set()
        self.user2folloee = {}
        # use the id: node
        self.user2tweet = {}
        self.time_stamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time_stamp+=1
        tweet = TweetNode(tweetId,self.time_stamp)
        
        if userId not in self.user2folloee.keys():
            self.user2folloee[userId] = set([userId])
        else:
            self.user2folloee[userId].add(userId)


        if userId not in self.user2tweet.keys():
            self.user2tweet[userId] = tweet
        else:
            prev = self.user2tweet[userId]  
            tweet.next = prev
            self.user2tweet[userId] = tweet        

    def getNewsFeed(self, userId: int) -> List[int]:
        
        followee = self.user2folloee[userId]

        out_list = []
        
        for id_ in followee:
            tweet = self.user2tweet[id_]
            p = tweet
            while p:
                out_list.append((p.tweetId,p.time_stamp))
                p = p.next
            
        out_list.sort(key = lambda p:p[1], reverse=True)

        out_list = [p[0]  for p in out_list]
        return out_list[:10]
        


    def follow(self, followerId: int, followeeId: int) -> None:
        
        if followerId not in self.user2folloee.keys():
            self.user2folloee[followerId] = set([followeeId])
        else:
            self.user2folloee[followerId].add(followeeId)



    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.user2folloee[followerId].discard(followeeId)

