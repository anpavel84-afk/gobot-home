"""Fixed display-only HOST v2 snapshot. No URLs, instructions or actions."""
FIELDS={'revision','utc','utc_offset_minutes','weather_available','temperature_tenths','weather_icon','observed_at'}

def valid_snapshot(data):
    if not isinstance(data,dict) or set(data)!=FIELDS or type(data['weather_available']) is not bool:return False
    limits={'revision':(1,2**32-1),'utc':(1700000000,4102444800),
        'utc_offset_minutes':(-840,840),'temperature_tenths':(-1000,700),
        'weather_icon':(0,7),'observed_at':(0,4102444800)}
    if any(type(data[k]) is not int or not lo<=data[k]<=hi for k,(lo,hi) in limits.items()):return False
    if data['weather_available']:
        return data['utc']-1800<=data['observed_at']<=data['utc']+300
    return data['temperature_tenths']==0 and data['weather_icon']==7 and data['observed_at']==0
