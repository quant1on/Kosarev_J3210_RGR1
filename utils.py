import typing as tp

def Monte_Karlo_Method(experiment_function: tp.Callable[..., bool], iteration_number: int = 100_000, **experiment_function_args: tp.Any) -> tp.Tuple[int, int, float]:
    success = 0

    for i in range(iteration_number):
        if experiment_function(**experiment_function_args):
            success += 1
    
    return (success, iteration_number - success, success / iteration_number)

