import requests

url = 'https://v1.hitokoto.cn/'

try:
    r = requests.get(url,timeout=5)
    r.raise_for_status()          # 4xx/5xx 直接抛 HTTPError
    print('状态码:', r.status_code)
    data = r.json()
    print('句子：', data.get('hitokoto', '没有拿到句子'))
    print('出处：', data.get('from', '未知出处'))
    print('作者：', data.get('from_who') or '未知')
    print('类型：', data.get('type', '未知类型'))

except requests.JSONDecodeError as e:
    print('返回内容不是合法 JSON:', e)
    print('原始内容前200字:', r.text[:200])
except requests.RequestException as e:
    print('请求出错：', e)