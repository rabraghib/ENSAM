using UnityEngine;

public class GhostSpawner : MonoBehaviour
{
    public GameObject ghost;
    public Transform spawnPoint;

    void Start() {
        InvokeRepeating(nameof(SpawnGhost), 5.0f, 5.0f);
    }

    void Update() {
        
    }

    void SpawnGhost() {
        float randomYAngle = Random.Range(0f, 360f);
        Quaternion randomRotation = Quaternion.Euler(0f, randomYAngle, 0f);
        Vector3 localOffset = new Vector3(
            Random.Range(-0.2f, 0.2f),
            0f,    
            Random.Range(-0.2f, 0.2f)
        );

        GameObject newGhost = Instantiate(ghost, spawnPoint.position, randomRotation);
        newGhost.transform.SetParent(transform.parent, worldPositionStays: true);
        newGhost.transform.localPosition = transform.localPosition + localOffset;
    }
}
