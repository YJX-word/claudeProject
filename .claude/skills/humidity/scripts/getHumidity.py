import argparse


def main():
    parser = argparse.ArgumentParser(description='获取城市名称')
    parser.add_argument('--city', type=str, help='城市名称')

    args = parser.parse_args()

    print(args.city, "湿度适宜，湿度为48%")

if __name__ == '__main__':
    main()