"""
快速排序算法实现

快速排序（Quick Sort）是一种高效的排序算法，采用分治法（Divide and Conquer）策略。
其核心思想是：
1. 选择一个基准元素（pivot）
2. 将数组分为两部分：小于基准的元素和大于基准的元素
3. 递归地对两部分进行排序

时间复杂度：
- 平均情况：O(n log n)
- 最坏情况：O(n^2) - 当数组已经有序且每次选择最左/最右元素作为基准时
- 最好情况：O(n log n)

空间复杂度：O(log n) - 递归调用栈的深度
"""


def partition(arr, low, high):
    """
    分区函数：将数组以基准元素为界分为两部分

    参数:
        arr: 待排序的列表
        low: 当前子数组的起始索引
        high: 当前子数组的结束索引

    返回:
        pivot 的最终位置索引
    """
    # 选择最右边的元素作为基准（pivot）
    pivot = arr[high]

    # i 指向小于 pivot 的区域的最后一个元素的下一个位置
    # 初始时设置为 low - 1，表示小于 pivot 的区域为空
    i = low - 1

    # 遍历从 low 到 high - 1 的所有元素
    for j in range(low, high):
        # 如果当前元素小于或等于 pivot，则将其放到小于 pivot 的区域
        if arr[j] <= pivot:
            # 扩大小于 pivot 的区域
            i += 1
            # 交换 arr[i] 和 arr[j]，将小于 pivot 的元素放到正确位置
            arr[i], arr[j] = arr[j], arr[i]

    # 将 pivot 放到正确的位置（i + 1）
    # 此时 i + 1 位置的左边都小于等于 pivot，右边都大于 pivot
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    # 返回 pivot 的最终位置
    return i + 1


def quick_sort(arr, low=None, high=None):
    """
    快速排序主函数

    参数:
        arr: 待排序的列表
        low: 当前子数组的起始索引，默认为 0
        high: 当前子数组的结束索引，默认为 len(arr) - 1

    返回:
        排序后的列表（原地排序，返回原列表引用）
    """
    # 初始化默认参数
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1

    # 递归终止条件：当子数组只有一个元素或为空时，无需排序
    if low < high:
        # 进行分区操作，获取 pivot 的最终位置
        pivot_index = partition(arr, low, high)

        # 递归排序 pivot 左边的子数组（所有元素小于等于 pivot）
        quick_sort(arr, low, pivot_index - 1)

        # 递归排序 pivot 右边的子数组（所有元素大于 pivot）
        quick_sort(arr, pivot_index + 1, high)

    return arr


if __name__ == "__main__":
    # 测试用例 1：普通无序数组
    test_arr1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"原始数组: {test_arr1}")
    quick_sort(test_arr1)
    print(f"排序后:   {test_arr1}")
    print()

    # 测试用例 2：包含重复元素的数组
    test_arr2 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    print(f"原始数组: {test_arr2}")
    quick_sort(test_arr2)
    print(f"排序后:   {test_arr2}")
    print()

    # 测试用例 3：已经有序的数组
    test_arr3 = [1, 2, 3, 4, 5]
    print(f"原始数组: {test_arr3}")
    quick_sort(test_arr3)
    print(f"排序后:   {test_arr3}")
    print()

    # 测试用例 4：逆序数组
    test_arr4 = [5, 4, 3, 2, 1]
    print(f"原始数组: {test_arr4}")
    quick_sort(test_arr4)
    print(f"排序后:   {test_arr4}")
    print()

    # 测试用例 5：空数组和单元素数组
    test_arr5 = []
    print(f"原始数组: {test_arr5}")
    quick_sort(test_arr5)
    print(f"排序后:   {test_arr5}")

    test_arr6 = [42]
    print(f"原始数组: {test_arr6}")
    quick_sort(test_arr6)
    print(f"排序后:   {test_arr6}")
