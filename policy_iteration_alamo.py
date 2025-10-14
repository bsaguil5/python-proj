# a = 0, 1 with porsche, jalopy
# S = 1...20 and 21 which is the absorbing state
import math
import numpy as np
# state space
S = [1,2,3,4,5,6]
   #start, c1, c2, 900, 1000,0
actions = {1, 2, 3, 4}
        # move to C1, move to C2, move back, fire
gamma =.9

def prob_t_f(s,a,s_p):
    if a==1:
        if s==1 and s_p==2:
            return 1
    if a==2:
        if s==1 and s_p==3:
            return 1
    if a == 4:
        if s == 3 and s_p == 6:
            return .4
        if s== 3 and s_p == 5:
            return .6
        if s==2 and s_p == 5:
            return .1
        if s==2 and s_p == 4:
            return .9
    if a==3:
        if s==3 and s_p == 1:
            return 1
        if s==2 and s_p == 1:
            return 1
    return 0
    
         

def reward(s,a):
    if(s == 6):
        return 2000 
    else: 
        return 0

# lookahead function with n_epochs 1000 and with the policy pi used.
# we need to make a general purpose function which uses a to give the value
# for a particular action a and a state s. 
def lookahead(U,s,a):
    return reward(s,a) + gamma*sum([ prob_t_f(s,a,s_p)*U(s_p) for s_p in S])

# more accurate than policy iteration and evaluation alone but is very costly i think
# bellman made dynamic programming the ideal depth is just when we get to 0
# start state, d depth, U -> value function
def forward_search(s,d,U):
    if d <= 0:
        return (None,U(s))
    best_a, best_u = (None, -np.inf)
    def U_prime(s): return (forward_search(s,d-1,U))[1]
    for a in actions:
        u = lookahead(U_prime, s, a)
        if u > best_u:
            best_a, best_u = (a, u)
    return best_a, best_u



# greedy takes a value function estimate (long-term expected utility) and a state,
# and gives the action from that state that maximizes the lookahead equation
# it loops through and tries all different actions, keeping the one that maximizes
# the long-term expected utility.
def greedy(U,s):
    best_u = 0
    best_a = 1
    for a in actions:
        u = lookahead(U, s, a)
        if u > best_u:
            best_a = a
            best_u = u

    return best_a


# policy_eval takes a policy and a number of epochs 
# it sets the initial value function to the reward at that state
# then it updates the value function by using the lookahead function
# and repeatedly doing lookahead, getting the values from next states,
# etc, and it will converge eventually to the long-term expected utility
# of using the policy at the states
def policy_eval(policy,n_epochs):
    u_pi = [reward(s,policy[s-1]) for s in S]
    u_pi_old = np.zeros(len(S),)
    u_pi_1 = np.copy(u_pi) 
    t = 0
    while( t < n_epochs):
        u_pi_old = u_pi
        for s in S:
            u_pi[s-1] = lookahead(u_pi_old,s,policy[s-1])
        t += 1
    
    return u_pi

# policy_iteration takes an initial policy pi_0, number of epochs to run, number of epochs to run policy_eval
# every time it goes into the loop, it tries out the current best policy,
# and changes the policy if it will improve the long-term expected utility at the next state
# it keeps doing this. 
def policy_iteration(pi_0,n_epochs,n_pe_epochs):
    pi = pi_0
    for _ in range(n_epochs):
        U = policy_eval(pi, n_pe_epochs)
        pi = [greedy(U,s) for s in S]

    return pi     


def zero_val_fn(s):
    return 0

def simulate(s, d, U, N, a, Q):
    if d <= 0:
        return U(s) 
    if (s, a) not in N:
        for a_p in actions:
            N[(s,a_p)] = 0
            Q[(s,a_p)] = 0
        return U(s)
    a = explore(s)
    s_prime, r = randstep(s,a)
    q = r + gamma*simulate(s_prime, d-1, U, N , a , Q)
    N[(s,a)] += 1
    Q[(s,a)] += (q-Q[(s,a)]) / N[(s,a)]

    return q 




        



policy = np.ones(len(S))
n_pe_epochs = 1000
n_pi_epochs = 10

#pi_hat = policy_iteration(policy,n_pi_epochs,n_pe_epochs)
'''
fs_s = 
fs_d = 
fs_U = 
'''


b_a,b_u = forward_search(1,4,lambda s:0)

#print(pi_hat)

print(b_u)
print(b_a)
