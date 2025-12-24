using UnityEngine;

public class BlocksScript : MonoBehaviour
{
    public GameObject block;
    public Material[] materials;
    public int offset = 0;

    private GameObject obj;

    void Start()
    {
        SpawnBlocks();        
    }

    void Update()
    {        
    }

    void FixedUpdate() {
        Rigidbody rb = obj.GetComponent<Rigidbody>();
        if (rb == null) return;


    }

    
    void SpawnBlocks() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 6; j++) {
                GameObject newBlock = Instantiate(block, transform);
                newBlock.transform.localPosition = new Vector3(-80 + j * 32, offset + 60 - i * 6, 0);
                if (materials.Length > 0) {
                    int randomIndex = Random.Range(0, materials.Length);
                    
                    Renderer blockRenderer = newBlock.GetComponent<Renderer>();
                    if (blockRenderer != null) {
                        blockRenderer.material = materials[randomIndex];
                    }
                }
                obj = newBlock;
            }
        }
        block.SetActive(false);
    }
}
