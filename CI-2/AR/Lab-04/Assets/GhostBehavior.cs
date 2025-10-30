using UnityEngine;

public class GhostBehavior : MonoBehaviour
{
    void Start()
    {
        // Debug.Log("New ghost spawned!");
        
    }

    void Update()
    {
        
    }


    void OnBecameInvisible() {
        Destroy(gameObject);
    }
}
