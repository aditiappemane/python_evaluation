def analyze_numbers(nums):
    if not nums or not all(isinstance(n,int)for n in nums):
        raise ValueError("give a non-empty list,given list is empty")
    return{
        "Mean",
        "Median",
        "Mode",
        "Variance"
    }