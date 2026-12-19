class Twitter:

    def __init__(self):
        # Monotonic counter
        self.tweet_count = 0

        # Map of user_id to their most recent tweets represented by a heap
        self.user_tweets = defaultdict(list)

        # Map of user_id to all of their follows
        self.user_follows = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        tweets = self.user_tweets[userId]
        self.tweet_count += 1
        self.user_tweets[userId].append((self.tweet_count, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # First store all latest tweetId from all of the followers
        # Heapify it

        # For each latest tweet 
        # -> pop the latest tweet -> insert to result
        # -> get the information and then heappush the data in the right before that tweet

        result = []
        minHeap = []

        followers = self.user_follows[userId].add(userId)

        for followeeId in self.user_follows[userId]:
            if followeeId in self.user_tweets and self.user_tweets[followeeId]:
                count, tweetId = self.user_tweets[followeeId][-1]
                minHeap.append((-count, tweetId, followeeId, len(self.user_tweets[followeeId]) - 2))
        
        heapq.heapify(minHeap)

        while minHeap and len(result) < 10:
            _, tweetId, followeeId, index = heapq.heappop(minHeap)
            result.append(tweetId)

            if index >= 0:
                count, tweetId = self.user_tweets[followeeId][index]
                heapq.heappush(minHeap, (-count, tweetId, followeeId, index - 1))
        
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.user_follows[followerId]:
            self.user_follows[followerId].remove(followeeId)

