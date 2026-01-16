from time import sleep
import argparse
import random
import time  # 确保导入time模块来获取时间

def main(args):
    message_list = [
        "起来活动一下，喝点水吧！",
        "看看远方，让眼睛休息一下。",
        "做几个深呼吸，放松身心。",
        "伸展一下肩膀和颈椎吧。",
        "站起来走一走，促进血液循环。"
    ]
    
    print(f"健康提醒器已启动！每隔 {args.interval} 分钟提醒一次。")
    print("要停止程序，请按 Ctrl + C。")

    try:
        while True:
            sleep(args.interval * 60)
            random_message = random.choice(message_list)
            
            # 核心修改：用打印代替桌面通知
            print(f"\n🔔 健康提醒 [{time.strftime('%H:%M:%S')}]: {random_message}")
            print("-" * 40)  # 一条分割线，让提醒更醒目
            
    except KeyboardInterrupt:
        print("\n健康提醒器已退出。保持健康！")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', '--interval', type=int, default=20, help='提醒间隔时间（分钟）')
    args = parser.parse_args()
    main(args)
