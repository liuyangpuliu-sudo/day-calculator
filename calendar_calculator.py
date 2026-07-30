
import datetime
import sys

try:
    from chinese_calendar import is_holiday, is_workday, get_holiday_detail
except ImportError:
    print("错误: 未找到 'chinesecalendar' 库。")
    print("请运行以下命令安装依赖: pip install chinesecalendar")
    sys.exit(1)

def parse_date(date_str):
    """
    解析用户输入的日期字符串，支持多种格式。
    支持的格式: YYYY-MM-DD, YYYY/MM/DD, YYYYMMDD
    """
    formats = ["%Y-%m-%d", "%Y/%m/%d", "%Y%m%d"]
    for fmt in formats:
        try:
            return datetime.datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"无法解析日期格式: {date_str}。请使用 YYYY-MM-DD, YYYY/MM/DD 或 YYYYMMDD 格式。")

def check_date_status(target_date):
    """
    检查指定日期的状态（工作日、节假日、周末）。
    """
    # 获取星期几 (0=Monday, 6=Sunday)
    weekday = target_date.weekday()
    is_weekend = weekday >= 5
    
    # 使用 chinesecalendar 库判断
    # is_workday 返回 True 表示是工作日（包括因调休而上班的周末）
    # is_holiday 返回 True 表示是节假日（包括周末和法定假日）
    
    workday_flag = is_workday(target_date)
    holiday_flag = is_holiday(target_date)
    
    status_info = {
        "date": target_date,
        "weekday_str": ["周一", "周二", "周三", "周四", "周五", "周六", "周日"][weekday],
        "is_weekend_raw": is_weekend,
        "is_workday": workday_flag,
        "is_holiday": holiday_flag,
        "holiday_name": None
    }
    
    # 获取具体的节假日名称（如果是节假日）
    if holiday_flag:
        on_holiday, holiday_name = get_holiday_detail(target_date)
        if on_holiday:
            status_info["holiday_name"] = holiday_name
    
    return status_info

def print_result(info):
    """
    格式化输出结果。
    """
    date_str = info["date"].strftime("%Y年%m月%d日")
    weekday_str = info["weekday_str"]
    
    print("-" * 40)
    print(f"📅 日期: {date_str} ({weekday_str})")
    
    if info["is_workday"]:
        if info["is_weekend_raw"]:
            print("✅ 状态: 工作日 (调休上班)")
        else:
            print("✅ 状态: 工作日")
    else:
        if info["holiday_name"]:
            print("🏖️ 状态: 节假日")
            print(f"🎉 节日: {info['holiday_name']}")
        else:
            print("🛌 状态: 休息日 (周末)")
            
    print("-" * 40)

def main():
    print("=" * 40)
    print("   Python 日历计算器 (中国节假日版)")
    print("=" * 40)
    print("提示: 输入 'q' 或 'exit' 退出程序")
    print("支持格式: 2024-05-01, 2024/05/01, 20240501")
    print("=" * 40)
    
    while True:
        user_input = input("\n请输入日期: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() in ['q', 'exit', 'quit']:
            print("再见了宝宝！")
            break
            
        try:
            target_date = parse_date(user_input)
            # 简单的范围检查，避免查询过远未来或过去导致库不支持（chinesecalendar通常支持近年数据）
            if target_date.year < 2004 or target_date.year > 2026:
                print("⚠️ 警告: 该库主要支持 2004-2026 年的数据，结果可能不准确。")
            
            info = check_date_status(target_date)
            print_result(info)
            
        except ValueError as e:
            print(f"❌ 输入错误: {e}")
        except Exception as e:
            print(f"❌ 发生未知错误: {e}")

if __name__ == "__main__":
    main()
