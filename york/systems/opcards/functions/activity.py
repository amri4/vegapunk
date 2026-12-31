def track_activity(guild_id, user_id):
    activity = {}
    if guild_id not in activity:
        activity[guild_id] = {
            "messages": 0,
            "members": set()
        }
    activity[guild_id]["messages"] += 1
    activity[guild_id]["members"].add(user_id)

    if activity[guild_id]["messages"] >= 20 and len(activity[guild_id]["members"]) >= 2:
        return True
    else:
        return False