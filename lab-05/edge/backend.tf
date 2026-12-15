terraform {
  backend "http" {
    key            = "lab-05-edge"
    address        = "https://grizik.tech/tfstate/alienmasterr/lab-05-edge"
    lock_address   = "https://grizik.tech/tfstate/alienmasterr/lab-05-edge/lock"
    unlock_address = "https://grizik.tech/tfstate/alienmasterr/lab-05-edge/lock"
    lock_method    = "POST"
    unlock_method  = "DELETE"
    retry_wait_min = 5
  }
}