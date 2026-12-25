#include <bits/stdc++.h>
using namespace std;
typedef pair<int, int> pii;
const int N = 6, INF = 1e9;
vector<pii> adj[N];
void dijkstra(int s, int dist[], int par[]) {
    fill(dist, dist + N, INF);
    fill(par, par + N, -1);
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    dist[s] = 0;

    pq.push({0, s});

    while (!pq.empty()) {
        auto[d, u] = pq.top();
        pq.pop();
        if(d > dist[u]) continue;
        
        for (auto[v, w] : adj[u]) {
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                par[v] = u;
                pq.push({dist[v], v});
            }
        }
    }
}

int main() {
    int E[][3] = {{0, 1, 4}, {0, 2, 2}, {1, 2, 1}, {1, 3, 5}, {2, 3, 8},
                    {2, 4, 10}, {3, 4, 2}, {3, 5, 6}, {4, 5, 3}};
                
    for (auto &e : E){
        adj[e[0]].push_back({e[1], e[2]});
        adj[e[1]].push_back({e[0], e[2]});
    }

    int dist[N], par[N];
    dijkstra(0, dist, par);
    for ( int i = 0; i < N; i++){
        cout<< dist[i] << " ";
    }
}