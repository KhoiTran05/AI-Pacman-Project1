# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]


def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first (Q1).

    Graph-search DFS: avoids re-expanding already-visited states.
    Uses a Stack whose items are (state, actions_so_far).
    Returns a list of actions leading from start to goal.
    """
    stack = util.Stack()
    start = problem.getStartState()
    stack.push((start, []))  
    visited = set()

    while not stack.isEmpty():
        state, actions = stack.pop()

        if state in visited:
            continue
        visited.add(state)

        if problem.isGoalState(state):
            return actions

        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                stack.push((successor, actions + [action]))

    return []  


def breadthFirstSearch(problem: SearchProblem):
    """
    Search the shallowest nodes in the search tree first (Q2).

    Graph-search BFS: guarantees the shortest path (in terms of number of
    actions) when all step costs are equal.
    Uses a Queue whose items are (state, actions_so_far).
    """
    queue = util.Queue()
    start = problem.getStartState()
    queue.push((start, []))
    visited = set()
    visited.add(start)  

    while not queue.isEmpty():
        state, actions = queue.pop()

        if problem.isGoalState(state):
            return actions

        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                visited.add(successor)
                queue.push((successor, actions + [action]))

    return []


def uniformCostSearch(problem: SearchProblem):
    """
    Search the node of least total cost first (Q3).

    UCS expands nodes in order of accumulated path cost g(n).
    Uses a PriorityQueue whose items are (state, actions, cost),
    prioritised by cost.
    """
    pq = util.PriorityQueue()
    start = problem.getStartState()
    pq.push((start, [], 0), 0)   
    visited = {}

    while not pq.isEmpty():
        state, actions, cost = pq.pop()

        
        if state in visited and visited[state] <= cost:
            continue
        visited[state] = cost

        if problem.isGoalState(state):
            return actions

        for successor, action, stepCost in problem.getSuccessors(state):
            newCost = cost + stepCost
            if successor not in visited or visited[successor] > newCost:
                pq.push((successor, actions + [action], newCost), newCost)

    return []


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0


def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """
    Search the node that has the lowest combined cost and heuristic first (Q4).

    A* expands nodes in order of f(n) = g(n) + h(n), where:
      g(n) = accumulated path cost from start to n
      h(n) = heuristic estimate of cost from n to goal

    With an admissible (and consistent) heuristic, A* finds the optimal path
    while expanding fewer nodes than UCS by pruning away costly directions
    early via the heuristic guidance.
    """
    pq = util.PriorityQueue()
    start = problem.getStartState()
    h_start = heuristic(start, problem)
    pq.push((start, [], 0), h_start)  
    visited = {}  

    while not pq.isEmpty():
        state, actions, g_cost = pq.pop()

        if state in visited and visited[state] <= g_cost:
            continue
        visited[state] = g_cost

        if problem.isGoalState(state):
            return actions

        for successor, action, stepCost in problem.getSuccessors(state):
            new_g = g_cost + stepCost
            if successor not in visited or visited[successor] > new_g:
                h = heuristic(successor, problem)
                pq.push((successor, actions + [action], new_g), new_g + h)

    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
