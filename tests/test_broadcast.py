from broadcast.broadcast import get_broadcast_data, get_media_key, get_playback_url


def test_get_broadcast_data() -> None:
    data = get_broadcast_data("https://x.com/i/broadcasts/1RDGlAzQqqEJL")

    assert isinstance(data, dict)
    assert len(data.keys()) > 0


def test_get_media_key() -> None:
    data = {
        "broadcasts": {
            "1RDGlAzQqqEJL": {
                "id": "1RDGlAzQqqEJL",
                "broadcast_id": "1RDGlAzQqqEJL",
                "media_key": "28_2021602522801242112",
                "media_id": "2021602522801242112",
                "created_at_ms": "1770822575636",
                "updated_at_ms": "1772029642047",
                "language": "en",
                "image_url": "https://prod-fastly-us-west-2.video.pscp.tv/Transcoding/v1/replay_thumbnail/us-west-2/periscope-replay-direct-prod-us-west-2-public/eyJkIjowfQ/BmY63zaa24XajQJ5Brrv9Jsyznzo7KkfPPA8ve50YRZ1FyOguUZQUQBfUnGTRWwUX-29F0n1mY7fs2fNK6fKZg/chunk_1772029632571746039_347_a.jpg?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsInZlcnNpb24iOiIyIn0.eyJBbGxvd2VkUHJvdG9jb2xzIjpbInRodW1iIl0sIkJyb2FkY2FzdElkIjoiMVJER2xBelFxcUVKTCIsIkdyYW50VHlwZSI6InJlYWQiLCJHcmFudGVkQXQiOjE3NzIxODg3NDMsIkdyYW50ZWRUbyI6InR3LTIwMjczMzAzNDAyNDgwNjQwMDAiLCJTdHJlYW1OYW1lIjoiQm1ZNjN6YWEyNFhhalFKNUJycnY5SnN5em56bzdLa2ZQUEE4dmU1MFlSWjFGeU9ndVVaUVVRQmZVbkdUUld3VVgtMjlGMG4xbVk3ZnMyZk5LNmZLWmciLCJleHAiOjE3NzIzNjE1NDN9.eOM_v5Tokb8NP0bmTbkzkVAhTkfpL8aYkwljZnxfv-s&service=proxsee&digest=LqH-sCgLYkQIqNv9-G6Vv-4JJieKU37FnhHRYBX8z64",
                "image_url_small": "https://prod-fastly-us-west-2.video.pscp.tv/Transcoding/v1/replay_thumbnail/us-west-2/periscope-replay-direct-prod-us-west-2-public/eyJkIjoxMjh9/BmY63zaa24XajQJ5Brrv9Jsyznzo7KkfPPA8ve50YRZ1FyOguUZQUQBfUnGTRWwUX-29F0n1mY7fs2fNK6fKZg/chunk_1772029632571746039_347_a.jpg?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsInZlcnNpb24iOiIyIn0.eyJBbGxvd2VkUHJvdG9jb2xzIjpbInRodW1iIl0sIkJyb2FkY2FzdElkIjoiMVJER2xBelFxcUVKTCIsIkdyYW50VHlwZSI6InJlYWQiLCJHcmFudGVkQXQiOjE3NzIxODg3NDMsIkdyYW50ZWRUbyI6InR3LTIwMjczMzAzNDAyNDgwNjQwMDAiLCJTdHJlYW1OYW1lIjoiQm1ZNjN6YWEyNFhhalFKNUJycnY5SnN5em56bzdLa2ZQUEE4dmU1MFlSWjFGeU9ndVVaUVVRQmZVbkdUUld3VVgtMjlGMG4xbVk3ZnMyZk5LNmZLWmciLCJleHAiOjE3NzIzNjE1NDN9.eOM_v5Tokb8NP0bmTbkzkVAhTkfpL8aYkwljZnxfv-s&service=proxsee&digest=LqH-sCgLYkQIqNv9-G6Vv-4JJieKU37FnhHRYBX8z64",
                "image_url_medium": "https://prod-fastly-us-west-2.video.pscp.tv/Transcoding/v1/replay_thumbnail/us-west-2/periscope-replay-direct-prod-us-west-2-public/eyJkIjozNjB9/BmY63zaa24XajQJ5Brrv9Jsyznzo7KkfPPA8ve50YRZ1FyOguUZQUQBfUnGTRWwUX-29F0n1mY7fs2fNK6fKZg/chunk_1772029632571746039_347_a.jpg?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsInZlcnNpb24iOiIyIn0.eyJBbGxvd2VkUHJvdG9jb2xzIjpbInRodW1iIl0sIkJyb2FkY2FzdElkIjoiMVJER2xBelFxcUVKTCIsIkdyYW50VHlwZSI6InJlYWQiLCJHcmFudGVkQXQiOjE3NzIxODg3NDMsIkdyYW50ZWRUbyI6InR3LTIwMjczMzAzNDAyNDgwNjQwMDAiLCJTdHJlYW1OYW1lIjoiQm1ZNjN6YWEyNFhhalFKNUJycnY5SnN5em56bzdLa2ZQUEE4dmU1MFlSWjFGeU9ndVVaUVVRQmZVbkdUUld3VVgtMjlGMG4xbVk3ZnMyZk5LNmZLWmciLCJleHAiOjE3NzIzNjE1NDN9.eOM_v5Tokb8NP0bmTbkzkVAhTkfpL8aYkwljZnxfv-s&service=proxsee&digest=LqH-sCgLYkQIqNv9-G6Vv-4JJieKU37FnhHRYBX8z64",
                "pre_live_slate": "3_2021602444153651200",
                "status": "Starlink Mission",
                "broadcast_source": "livecms",
                "available_for_replay": True,
                "user_id": "1raQZonlMGYKz",
                "twitter_user_id": "34743251",
                "user_display_name": "SpaceX",
                "username": "SpaceX",
                "twitter_username": "SpaceX",
                "profile_image_url": "https://pbs.twimg.com/profile_images/1697749409851985920/HbrI04tM_reasonably_small.jpg",
                "state": "ENDED",
                "is_locked": False,
                "friend_chat": True,
                "has_moderation": True,
                "height": 2160,
                "width": 3840,
                "camera_rotation": 0,
                "has_location": False,
                "lat": 0.0,
                "lng": 0.0,
                "tweet_id": "2021602560566759627",
                "tweet_external": True,
                "total_watching": "37935",
                "total_watched": "105833",
                "start_ms": "1772028595549",
                "end_ms": "1772029640968",
                "scheduled_start_ms": "1772028600000",
                "scheduled_end_ms": "1772038440000",
                "ping_ms": "1772029633698",
                "unavailable_in_periscope": True,
                "private_chat": True,
                "chat_option": 3,
                "no_hearts": True,
                "view_count_graph": [],
                "is_high_latency": True,
                "replay_title_edited": True,
                "pre_live_slate_url": "https://pbs.twimg.com/media/HA4stkjXAAAgT0r.jpg",
                "version": 122,
            }
        },
        "events": {},
    }

    assert get_media_key(data) == "28_2021602522801242112"
    assert get_media_key({}) is None
    assert get_media_key({"broadcasts": {}}) is None


def test_get_playback_url() -> None:
    media_key = "28_2021602522801242112"

    assert (
        get_playback_url(media_key)
        == "https://prod-fastly-us-west-2.video.pscp.tv/Transcoding/v1/hls/BmY63zaa24XajQJ5Brrv9Jsyznzo7KkfPPA8ve50YRZ1FyOguUZQUQBfUnGTRWwUX-29F0n1mY7fs2fNK6fKZg/non_transcode/us-west-2/periscope-replay-direct-prod-us-west-2-public/master_dynamic_16674714432618967153.m3u8?type=replay"
    )
    assert get_playback_url("random") is None
