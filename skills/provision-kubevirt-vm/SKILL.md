---
name: provision-kubevirt-vm
description: "Deploy a KubeVirt VM from an uploaded cloud image with virtctl and CDI. Use for DataVolume uploads, root-disk clones, cloud-init, and attach or clone failures."
---

# Provision a KubeVirt VM

## When to use

- You need a VM on a KubeVirt cluster and you have a cloud image file or URL.
- A root disk stays `Pending`, a `DataVolume` fails to clone, or an upload fails.
- A VM starts but cannot write its disk because two VMs share one volume.

## Inputs

- Namespace, VM name, image file or URL, disk size, and storage class.
- CPU, memory, disk bus, network, and cloud-init user.
- Namespace quota and egress rules for the image host and package mirrors.
- SSH public key for the guest.

Check the namespace `LimitRange` before you size the VM. The pod request must fit the limit.

## Workflow

1. Confirm the cluster context and namespace. Run `oc whoami` and `oc project`. Read the quota before you upload.
2. Download the cloud image. Verify the checksum when the publisher provides one.
3. Upload the image to a `DataVolume`. Let CDI create the PVC. Wait for the phase `Succeeded`.
4. Define the VM. Reference the `DataVolume` by name in `spec.template.spec.volumes`.
5. Add cloud-init data. Set the user, the SSH key, and `ssh_pwauth`.
6. Apply the manifest. Watch the VMI phase and the events.
7. Test SSH and outbound access from the guest.

## Choose the disk model

Two models work. A shared `DataVolume` is one PVC that many VMs reference. It is simple and saves space. Only one VM can write it at a time. A per-VM clone gives each VM a private PVC. That costs one full copy per VM and it uses more space.

Shared disk:

```yaml
spec:
  template:
    spec:
      volumes:
        - name: rootdisk
          dataVolume:
            name: <image-dv>
```

Per-VM clone:

```yaml
spec:
  dataVolumeTemplates:
    - metadata:
        name: <vm-name>-rootdisk
      spec:
        source:
          pvc:
            name: <golden-image-pvc>
            namespace: <namespace>
        storage:
          accessModes:
            - ReadWriteMany
          resources:
            requests:
              storage: 30Gi
          storageClassName: <storage-class>
  template:
    spec:
      volumes:
        - name: rootdisk
          dataVolume:
            name: <vm-name>-rootdisk
```

Some CDI versions require the `source.pvc.namespace` field. Run `oc explain datavolume.spec.source.pvc` to confirm.

The `DataVolume` name becomes the PVC name. Keep it unique for each VM. A copied manifest with only `metadata.name` changed still collides on the `DataVolume` name.

Deleting the VM can delete its cloned `DataVolume`. Check the owner reference before you rely on the clone for backup.

Snapshot clone needs a working `VolumeSnapshotClass` and CSI snapshot support. A snapshot that stays `ReadyToUse: false` blocks the clone. Fall back to a fresh image upload for each VM.

## Upload commands

| Task | Command |
|---|---|
| Upload to a new `DataVolume` | `virtctl image-upload dv <dv-name> --image-path <file> -n <namespace> --size <size> --insecure` |
| Upload to an existing PVC | `virtctl image-upload pvc <pvc-name> --no-create -n <namespace> --image-path <file> --insecure` |
| Watch the upload | `oc get dv <dv-name> -n <namespace> -w` |
| Check the PVC | `oc get pvc <pvc-name> -n <namespace> -o wide` |
| Start the VM | `oc apply -f <vm>.yaml` |
| Open the console | `virtctl console <vm> -n <namespace>` |
| Open SSH | `virtctl ssh <user>@vmi/<vm> -n <namespace> --identity-file <key>` |

`image-upload dv` creates the `DataVolume` and the PVC. `image-upload pvc --no-create` writes into a PVC that exists. The second form also needs a temporary `prime` PVC of the same size.

CDI creates a temporary `prime` PVC for the upload. That PVC needs the same size as the target PVC. The upload needs free quota for both. Read the quota before you start. A namespace with little free space fails late, after the transfer begins.

Use `--insecure` only when the endpoint has a self-signed certificate.

## Egress

Add egress rules for the image host, the package mirrors, and the container registry. A build that uses a container base image needs the registry endpoints, not only the image URL. Test the download from inside the guest before you start the build.

## Failure guide

| Symptom | Likely cause | Action |
|---|---|---|
| `DataVolume` or PVC stays `Pending` | No schedulable node, quota, or storage attach | Check events, quota, and the storage class. |
| `UnrecognizedDataSourceKind` on the upload PVC | The CDI upload source is not a registered populator | Treat it as a warning. The upload can still succeed. |
| `SnapshotForSmartCloneInProgress` for a long time | The CSI snapshot does not complete | Check `VolumeSnapshot` readiness. Fall back to a fresh upload. |
| `FailedAttachVolume` or `FailedMount` | The CSI driver cannot attach the volume | Check the `VolumeAttachment`, the PV, and the CSI controller. Escalate to storage. |
| `CrashLoopBackOff` in `virt-launcher`, QEMU write lock | Two VMs write one shared disk | Clone the disk for each VM. |
| `ErrorPvcNotFound` | The `DataVolume` or PVC lives in another namespace | Create the clone or upload in the VM namespace. |
| `Two claims are bound to the same volume` | A stale `prime` PVC or a duplicate upload | Delete the upload pod and the `prime` PVC. Retry. |
| `object has been modified` | A transient update conflict | Wait for the controller to retry. Restart the upload if it stays stuck. |
| The VM boots with no OS | The source PVC is empty | Confirm the `DataVolume` phase and the upload exit code. |

`UnrecognizedDataSourceKind` appears on a normal CDI upload. Do not remove the `usePopulator` annotation because of it.

A clone of an empty PVC is empty. A `Succeeded` `DataVolume` with no upload also produces an empty disk. Check the upload result first.

One storage volume can attach to one node at a time in many CSI drivers. A shared `ReadWriteMany` PVC can still fail with a QEMU write lock when two VMs start.

## Safety and cleanup

- Delete test pods and stale `prime` PVCs before you retry an upload.
- Do not delete a PVC until you know whether it holds the only copy of the image.
- Do not commit kubeconfig files, tokens, or cloud-init passwords.
- Use an SSH key for guest access. Use a password only in an isolated lab.
- Remove the VM, its `DataVolume`, and its PVC when the test ends.

## What this skill does not prove

- A running VMI does not prove the guest booted. Check the console or SSH.
- A `Succeeded` `DataVolume` does not prove the image is complete. Check the upload exit code and the file size.
- A successful clone does not prove the guest can write. Start two VMs only when each has its own disk.

## Report

Report the namespace, the VM name, the `DataVolume` phase, and the exact event text. Do not paste tokens or kubeconfig data.

## Scope and license

This skill is generic. It contains no host names, credentials, or environment identifiers. Apache-2.0. See the repository `LICENSE` file.
