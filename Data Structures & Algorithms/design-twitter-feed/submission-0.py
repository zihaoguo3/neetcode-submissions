class Twitter:

    def __init__(self):
        self.follower=defaultdict(set) 
        self.post=defaultdict(list) 
        self.time=0
        
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.post[userId].append((self.time,tweetId))
        self.time+=1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        followers={userId}
        visible_tweets=[]
        followers.update(self.follower[userId])
        for follower in followers:
            for time, tweets_id in self.post[follower]:
                visible_tweets.append((time,tweets_id))
        heapq.heapify_max(visible_tweets)
        tweets=[]
        while visible_tweets and len(tweets)<10:
            time, tweets_id=heapq.heappop_max(visible_tweets)
            tweets.append(tweets_id)
        return tweets
        
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].discard(followeeId)
