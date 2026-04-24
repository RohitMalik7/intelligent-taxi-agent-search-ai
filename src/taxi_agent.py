import gymnasium as gym
import time
import heapq
from collections import deque
import numpy as np

def get_user_input():
    print("Select search algorithm:")
    print("1. Breadth-First Search (BFS)")
    print("2. A* Search")
    
    while True:
        choice = input("Enter your choice (1 or 2): ")
        if choice in ['1', '2']:
            break
        print("Invalid input. Please enter 1 or 2.")
    
    while True:
        try:
            num_loops = int(input("Enter number of loops: "))
            if num_loops > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    return int(choice), num_loops

def decode_state(state):
    taxi_row = state // 500
    taxi_col = (state % 500) // 100
    pass_idx = (state % 100) // 5
    dest_idx = state % 5
    return taxi_row, taxi_col, pass_idx, dest_idx

def manhattan_distance(state):
    taxi_row, taxi_col, pass_idx, dest_idx = decode_state(state)
    locations = {
        0: (0, 0),  # Red
        1: (0, 4),  # Green
        2: (4, 0),  # Yellow
        3: (4, 3),  # Blue
        4: (2, 2)   # In-taxi passenger case
    }
    
    if pass_idx == 4:
        return abs(taxi_row - locations[dest_idx][0]) + abs(taxi_col - locations[dest_idx][1])
    elif pass_idx in locations:
        to_pickup = abs(taxi_row - locations[pass_idx][0]) + abs(taxi_col - locations[pass_idx][1])
        to_dest = abs(locations[pass_idx][0] - locations[dest_idx][0]) + abs(locations[pass_idx][1] - locations[dest_idx][1])
        return to_pickup + to_dest
    return 0

def bfs_search(env):
    initial_state = env.unwrapped.s
    queue = deque([(initial_state, [], 0)])  # Added reward tracking
    visited = {initial_state}
    
    while queue:
        state, path, total_reward = queue.popleft()
        env.unwrapped.s = state
        _, _, pass_idx, dest_idx = decode_state(state)
        if pass_idx == dest_idx:
            return path + [5], total_reward
        
        for action in range(6):
            env.unwrapped.s = state
            next_state, reward, terminated, _, _ = env.step(action)
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [action], total_reward + reward))
                if terminated:
                    return path + [action], total_reward + reward
    return [], 0

def a_star_search(env):
    initial_state = env.unwrapped.s
    frontier = [(0, initial_state, [], 0)]  # Added reward tracking
    visited = {initial_state: 0}
    
    while frontier:
        _, state, path, total_reward = heapq.heappop(frontier)
        env.unwrapped.s = state
        _, _, pass_idx, dest_idx = decode_state(state)
        if pass_idx == dest_idx:
            return path + [5], total_reward
        
        for action in range(6):
            env.unwrapped.s = state
            next_state, reward, terminated, _, _ = env.step(action)
            new_cost = len(path) + 1
            if next_state not in visited or new_cost < visited[next_state]:
                visited[next_state] = new_cost
                h_cost = manhattan_distance(next_state)
                heapq.heappush(frontier, (new_cost + h_cost, next_state, path + [action], total_reward + reward))
                if terminated:
                    return path + [action], total_reward + reward
    return [], 0

def visualize_execution(env, path, total_reward):
    env.reset()
    action_names = ["Move South", "Move North", "Move East", "Move West", "Pickup", "Dropoff"]
    current_reward = 0
    
    total_steps = len(path)
    
    for step, action in enumerate(path, 1):
        state, reward, terminated, _, _ = env.step(action)
        current_reward += reward
        if terminated:
            break
    
    return total_steps, current_reward

def evaluate_algorithm(env, search_func, num_runs):
    total_length, total_time, total_reward, success_count = 0, 0, 0, 0
    for _ in range(num_runs):
        env.reset()
        start_time = time.time()
        path, reward = search_func(env)
        exec_time = time.time() - start_time
        total_length += len(path)
        total_reward += reward
        total_time += exec_time
        if path:
            success_count += 1
    
    avg_length = total_length / num_runs if success_count else 0
    avg_time = total_time / num_runs
    avg_reward = total_reward / num_runs
    success_rate = (success_count / num_runs) * 100
    
    return avg_length, avg_time, avg_reward, success_rate

def main():
    env = gym.make("Taxi-v3").env
    algo_choice, num_loops = get_user_input()
    algorithms = [(bfs_search, "BFS"), (a_star_search, "A* Search")]
    
    if algo_choice == 2:
        algorithms.reverse()
    
    for search_func, algo_name in algorithms:
        avg_length, avg_time, avg_reward, success_rate = evaluate_algorithm(env, search_func, num_loops)
        print("\n====================================================")
        print("| Algorithm  | Avg Path Length | Exec Time | Success Rate | ")
        print("----------------------------------------------------")
        print(f"| {algo_name}  | {avg_length:.2f}  | {avg_time:.4f}s  | {success_rate:.2f}% | ")
        print("====================================================")
        
        env.reset()
        path, reward = search_func(env)
        total_steps, total_reward = visualize_execution(env, path, reward)
        print(f"Total Steps: {total_steps}")
        print(f"Total Reward: {total_reward}")
    
    env.close()

if __name__ == "__main__":
    main()
